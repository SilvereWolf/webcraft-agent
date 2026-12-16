"""Serve the Webcraft flowchart and stream local Codex activity."""
import json
import os
from pathlib import Path
import queue
import secrets
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parents[1]
ADDRESS = ("127.0.0.1", 47821)
ORIGIN = "http://%s:%d" % ADDRESS
TOKEN = secrets.token_hex(24)
SKILLS = {p.parent.name: p for p in (ROOT / "skills").glob("*/SKILL.md")}
LOCK = threading.Lock()
PREFIX = "WEBCRAFT_EVENT "


def report(action, name, reason):
    if name not in SKILLS or action not in ("load", "fail", "pass", "blocked"):
        raise SystemExit("Unknown skill or status")
    content = SKILLS[name].read_text() if action == "load" else ""
    print(PREFIX + json.dumps(dict(kind=action, name=name, text=reason[:350])))
    if content:
        print(content)


def instructions(prompt):
    helper = shlex.join([sys.executable, str(Path(__file__).resolve())])
    return f"""@webcraft-agent Execute the user's task inside this fresh isolated project.
Use the actual Webcraft plugin at {ROOT}. Read adapters/codex/skills/webcraft-agent/SKILL.md
and agents/webcraft-agent.md there first. Follow its router and workflow. You have a live observer.
For EVERY skill, starting with skill-router, run this standalone shell command to READ its SKILL.md
before using it. Replace NAME and REASON, keeping the reason short:
{helper} load NAME 'REASON'
Use the same command with fail, blocked or pass instead of load to report actual outcomes.
Report any failed check BEFORE recovery. Load the next skill using the command, even when returning
to a previous skill, and recheck after fixes. Never invent outcomes or run unnecessary skills.
Write project files only in the working directory. Do not publish, deploy, or contact others.
Give the user the actual result and any limitations in your final response.
User task:
{prompt}"""


def stream(process, events):
    for line in process.stdout:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        item = event.get("item", {})
        if event["type"] == "item.completed" and item.get("type") == "command_execution":
            output = item.get("aggregated_output", "")
            if output.startswith(PREFIX) and item.get("exit_code") == 0:
                try:
                    record = json.loads(output.splitlines()[0][len(PREFIX):])
                    if record["name"] in SKILLS and record["kind"] in ("load","pass","fail","blocked"):
                        events.put(record)
                except (KeyError, ValueError, TypeError):
                    pass
            elif item.get("exit_code"):
                events.put(dict(kind="note",text="Command exited with code %s." % item["exit_code"]))
        elif event["type"] == "item.completed" and item.get("type") == "agent_message":
            events.put(dict(kind="message",text=item["text"]))
        elif event["type"] in ("turn.failed", "error"):
            events.put(dict(kind="note",text=event.get("message") or event.get("error",{}).get("message","Codex error")))
    events.put(dict(kind="end",code=process.wait()))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != ORIGIN[7:] or self.path != "/":
            return self.send_error(404)
        html = (ROOT / "docs/index.html").read_text().replace('data-bridge=""', 'data-bridge="'+TOKEN+'"')
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Frame-Options","DENY")
        self.end_headers()
        self.wfile.write(html.encode())

    def do_POST(self):
        if (self.path != "/run" or self.headers.get("Host") != ORIGIN[7:]
                or self.headers.get("Origin") != ORIGIN or self.headers.get("X-Flow") != TOKEN):
            return self.send_error(403)
        length = self.headers.get("Content-Length","")
        if not length.isdecimal() or not 0 < int(length) <= 32768:
            return self.send_error(400)
        prompt = self.rfile.read(int(length)).decode().strip()
        if not prompt:
            return self.send_error(400)
        if not LOCK.acquire(False):
            return self.send_error(409)
        process = None
        try:
            self.send_response(200)
            self.send_header("Content-Type","application/x-ndjson")
            self.end_headers()
            runs = ROOT.parent / "webcraft-runs"
            runs.mkdir(exist_ok=True)
            folder = tempfile.mkdtemp(dir=runs,prefix="task-")
            self.emit(dict(kind="folder",text=folder))
            process = subprocess.Popen(["codex","exec","--ignore-user-config","--ephemeral",
                "--skip-git-repo-check","-s","workspace-write","--json","-"],cwd=folder,
                stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                text=True,start_new_session=True)
            process.stdin.write(instructions(prompt))
            process.stdin.close()
            events = queue.Queue()
            threading.Thread(target=stream,args=(process,events),daemon=True).start()
            while True:
                try:
                    event = events.get(timeout=1)
                except queue.Empty:
                    event = {"kind":"heartbeat"}
                self.emit(event)
                if event["kind"] == "end":
                    break
        except (BrokenPipeError, ConnectionResetError):
            return
        finally:
            if process and process.poll() is None:
                os.killpg(process.pid,signal.SIGTERM)
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid,signal.SIGKILL)
                    process.wait()
            LOCK.release()

    def emit(self,event):
        self.wfile.write((json.dumps(event)+"\n").encode())
        self.wfile.flush()


if __name__ == "__main__":
    if len(sys.argv)==4:
        report(*sys.argv[1:])
    else:
        if not shutil.which("codex"):
            raise SystemExit("Install the Codex CLI and sign in first.")
        with ThreadingHTTPServer(ADDRESS,Handler) as server:
            print("Webcraft live at "+ORIGIN,flush=True)
            if "--no-browser" not in sys.argv:
                webbrowser.open(ORIGIN)
            server.serve_forever()
