# One slice, one inspectable result

Before changing behavior, split the approved spec into a small user-visible slice. Assign stable IDs to observable criteria. Keep the approved input independent of the implementation: store its SHA-256 with the approval. Do not copy the candidate’s receipt back into the plan or replace failed checks with an easier test.

Keep proportion: typo-only, routine copy and formatting edits need the normal review, not a feature spec or new ADR. For a small behavior fix, a single criterion and a regression log suffice.

The slice can be as short as:

```json
{"slice":"continue-practice","goal":"Resume the selected section.","non_goals":["Cloud sync"],"approval":"project decision 7","criteria":[{"id":"AC-1","expect":"After reopening, the selected section plays.","method":"interaction-test"}],"decision":{"costly_to_reverse":false,"surprising":false,"real_tradeoff":false,"reason":"Uses the current storage model."}}
```

Record an Architecture Decision Record (ADR) only for a choice that is **costly to reverse, surprising later, and involved a real trade-off**. Record why, the chosen option and the meaningful alternative; link the existing decision instead of writing a duplicate. If all three apply, set `decision.adr` to a nonempty local artifact path inside the evidence root. Pin its bytes with `decision.adr_sha256` in the approved spec. An optional reference to an existing ADR must be pinned in exactly the same way. Otherwise the short reason is sufficient. Maintain the project’s existing ADR naming and supersession policy.

Test on the intended surface and exact candidate. Keep one result for every approved criterion; a failed, blocked or unrun one is not done. Include the observed steps/result in the artifact, not just a sketch or test name:

```json
{"slice":"continue-practice","spec_sha256":"<approved spec digest>","revision":"<tested build or commit ID>","results":[{"id":"AC-1","outcome":"pass","method":"interaction-test","artifact":"evidence/resume.log","sha256":"<digest of evidence/resume.log>"}]}
```

Run before claiming the slice complete, from the toolkit root:

```sh
python3 skills/design-continuity/scripts/check_slice.py spec.json receipt.json /path/to/evidence-root --approved-spec-sha256 "$APPROVED_SPEC_SHA256" --revision "$TESTED_REVISION"
```

Obtain the expected digest and tested build ID independently, not from the untrusted result. References are local, relative to the evidence root. The command checks traceability, coverage and file integrity. It cannot authenticate approval, verify that a person tested a device, prove what a screenshot depicts or decide whether a test is meaningful. Review the content; keep existing brand, screen-set, accessibility, platform and release gates.

For a fresh worker, pass the approved slice and digest, authorized decision/evidence references, actual failed checks, unresolved questions and one next step. Do not give it entire chats. If the references are missing, stale or revoked, stop rather than reconstruct a result.
