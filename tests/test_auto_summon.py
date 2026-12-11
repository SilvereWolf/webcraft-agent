"""Unit tests for hooks/auto-summon.py PreInvocation hook."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HOOK_PATH = REPO_ROOT / "hooks" / "auto-summon.py"


def run_hook(payload: object, raw_stdin: str | None = None) -> tuple[int, dict[str, object]]:
    stdin_text = raw_stdin if raw_stdin is not None else json.dumps(payload)
    proc = subprocess.run(
        [sys.executable, str(HOOK_PATH)],
        input=stdin_text,
        capture_output=True,
        text=True,
        check=False,
    )
    data = json.loads(proc.stdout.strip())
    return proc.returncode, data


class TestAutoSummonHook(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.artifact_dir = self.tmpdir.name

    def tearDown(self) -> None:
        self.tmpdir.cleanup()

    def _payload(
        self,
        prompt: str,
        *,
        invocation_num: int = 0,
        conversation_id: str = "conv-1",
    ) -> dict[str, object]:
        return {
            "conversationId": conversation_id,
            "invocationNum": invocation_num,
            "initialNumSteps": 0,
            "lastUserInput": prompt,
            "artifactDirectoryPath": self.artifact_dir,
            "hookEventName": "PreInvocation",
        }

    def assert_strict_directive(self, data: dict[str, object], expected_substring: str) -> None:
        self.assertEqual(set(data.keys()), {"injectSteps", "terminationBehavior"})
        self.assertEqual(data["terminationBehavior"], "")
        steps = data["injectSteps"]
        self.assertIsInstance(steps, list)
        self.assertEqual(len(steps), 1)
        sys_msg = steps[0]["systemMessage"]  # type: ignore[index]
        self.assertEqual(set(sys_msg.keys()), {"systemMessage"})
        text = sys_msg["systemMessage"]
        self.assertIn("[webcraft-agent]", text)
        self.assertIn(expected_substring, text)

    def test_landing_page_triggers_alpha(self) -> None:
        code, data = run_hook(
            self._payload("Build a high-converting landing page for my coffee brand")
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Alpha")

    def test_dashboard_triggers_beta_ga(self) -> None:
        code, data = run_hook(
            self._payload("Create a real-time analytics dashboard with Next.js")
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Beta/GA")

    def test_live_service_triggers_beta_ga(self) -> None:
        code, data = run_hook(
            self._payload("Build and deploy a live service webhook API for billing")
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Beta/GA")

    def test_existing_url_audit_upgrade_triggers(self) -> None:
        code, data = run_hook(
            self._payload(
                "Use webcraft on https://example.com to audit, test, record evidence, and improve it"
            )
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "trigger: existing-url-audit-upgrade")

    def test_explicit_at_mention_triggers(self) -> None:
        code, data = run_hook(
            self._payload("@webcraft-agent inspect https://myapp.dev and upgrade copy")
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Beta/GA")

    def test_handoff_and_workspace_requests_load_icm(self) -> None:
        for prompt in [
            "@webcraft-agent map this repo for handoff",
            "Design an ICM workspace",
            "@webcraft-agent propose an ICM workspace for reviewing briefs",
            "@webcraft-agent restructure this repository into an ICM workspace",
        ]:
            with self.subTest(prompt=prompt):
                code, data = run_hook(self._payload(prompt, conversation_id=prompt))
                self.assertEqual(code, 0)
                self.assert_strict_directive(data, "recommended depth: Workspace, trigger: icm-architect")

    def test_explicit_debug_request_keeps_debug_depth(self) -> None:
        for prompt in [
            "@webcraft-agent fix the mobile menu",
            "@webcraft-agent fix the crashing Design an ICM Workspace button",
        ]:
            with self.subTest(prompt=prompt):
                code, data = run_hook(self._payload(prompt, conversation_id=prompt))
                self.assertEqual(code, 0)
                self.assert_strict_directive(data, "recommended depth: Debug")

    def test_mid_turn_invocation_num_nonzero_is_noop(self) -> None:
        code, data = run_hook(
            self._payload("Build a SaaS dashboard", invocation_num=1)
        )
        self.assertEqual(code, 0)
        self.assertEqual(data, {})

    def test_debounce_same_conversation_only_fires_once(self) -> None:
        code1, data1 = run_hook(
            self._payload("Build a web app for invoices", conversation_id="conv-abc")
        )
        self.assertEqual(code1, 0)
        self.assertIn("injectSteps", data1)

        code2, data2 = run_hook(
            self._payload("Build another page in the web app", conversation_id="conv-abc")
        )
        self.assertEqual(code2, 0)
        self.assertEqual(data2, {})

    def test_different_conversation_fires_again(self) -> None:
        _, data1 = run_hook(self._payload("Build a SaaS app", conversation_id="conv-1"))
        _, data2 = run_hook(self._payload("Build a SaaS app", conversation_id="conv-2"))
        self.assertIn("injectSteps", data1)
        self.assertIn("injectSteps", data2)

    def test_opt_out_phrases_bypass_summon(self) -> None:
        for phrase in [
            "Build a website landing page, skip webcraft",
            "Create a dashboard with no webcraft please",
            "Design a portfolio without webcraft",
        ]:
            code, data = run_hook(self._payload(phrase, conversation_id=f"opt-{hash(phrase)}"))
            self.assertEqual(code, 0)
            self.assertEqual(data, {})

    def test_non_app_and_qa_prompts_stay_silent(self) -> None:
        for prompt in [
            "hi",
            "What is a React dashboard?",
            "Explain how REST APIs work",
            "Explain how to design an ICM workspace",
            "Do not use icm-architect",
            "Write a quick bash script to rename *.jpg files",
            "Run ls -la in my home folder",
        ]:
            code, data = run_hook(self._payload(prompt, conversation_id=f"qa-{hash(prompt)}"))
            self.assertEqual(code, 0)
            self.assertEqual(data, {}, f"Unexpectedly fired for: {prompt!r}")

    def test_malformed_and_empty_stdin_fail_open(self) -> None:
        for bad in ["", "   ", "{not valid json", "[]"]:
            code, data = run_hook({}, raw_stdin=bad)
            self.assertEqual(code, 0)
            self.assertEqual(data, {})

    def test_bare_git_repo_urls_do_not_false_trigger(self) -> None:
        code, data = run_hook(
            self._payload(
                "add this https://github.com/addyosmani/web-quality-skills.git and https://github.com/codewithowais/senior-backend-dev.git",
                conversation_id="git-repo-noop",
            )
        )
        self.assertEqual(code, 0)
        self.assertEqual(data, {})

    def test_web_quality_url_audit_triggers_beta_ga(self) -> None:
        code, data = run_hook(
            self._payload(
                "Audit Core Web Vitals and accessibility on https://example.com",
                conversation_id="cwv-audit",
            )
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Beta/GA")

    def test_backend_grpc_schema_triggers_beta_ga(self) -> None:
        code, data = run_hook(
            self._payload(
                "Design a production gRPC backend service and database schema",
                conversation_id="grpc-backend",
            )
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Beta/GA")

    def test_nb3_repo_url_does_not_false_trigger(self) -> None:
        code, data = run_hook(
            self._payload(
                "add this too https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library.git.",
                conversation_id="nb3-repo-noop",
            )
        )
        self.assertEqual(code, 0)
        self.assertEqual(data, {})

    def test_parallax_scrollytelling_triggers_alpha(self) -> None:
        code, data = run_hook(
            self._payload(
                "Build a 2.5D parallax scrollytelling site for a mountain tea house",
                conversation_id="nb3-parallax",
            )
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Alpha")

    def test_live2d_web_avatar_triggers_alpha(self) -> None:
        code, data = run_hook(
            self._payload(
                "Create a Live2D interactive web avatar from this portrait",
                conversation_id="nb3-live2d",
            )
        )
        self.assertEqual(code, 0)
        self.assert_strict_directive(data, "recommended depth: Alpha")


if __name__ == "__main__":
    unittest.main()
