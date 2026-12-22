# Human approval before promotion

Every Webcraft spec includes an evidence log, including assumed specs. Present the evidence before requesting each decision. Keep working on independent preparation only. A pending, stale or rejected decision blocks the dependent action.

```mermaid
flowchart TD
  A[Spec and acceptance criteria] --> B{Human approves scope?}
  B -->|Revise| A
  B -->|Yes| C{Paid media needed?}
  C -->|Yes| D[Check plan, shot and live quote]
  D --> E{Human approves amount and attempts?}
  E -->|No| D
  E -->|Yes| F[Submit once and save receipt]
  F -->|Rejected or uncertain| G[Reconcile job and spend]
  G -->|No output, resolve blocker| D
  G -->|Existing output| H[Review footage and poster]
  F -->|Output| H
  H -->|Human requests new shot| D
  H -->|Approved| I[Build and test]
  C -->|No| I
  I -->|Failed checks| I
  I -->|Test evidence| J{Human approves staging?}
  J -->|Revise| I
  J -->|Yes| K[Isolated staging preview and smoke tests]
  K --> L{Human approves exact production candidate?}
  L -->|No or changed| I
  L -->|Yes| M[Promote approved artifact]
  M --> N[Verify production and record evidence]
  N -->|Failure| O[Stop and request rollback approval]
```

## Evidence to show

- Scope review includes acceptance criteria and planned environments. For media, include the shot, current quote, model, attempt cap and approved references.
- Creative review includes the generated source and poster. Do not count provider acceptance as visual approval.
- Staging review includes the diff, test results, failures, retries and remaining risks. Use a separate preview without live secrets or production writes.
- Production review includes the immutable commit or artifact digest, staging URL, desktop and mobile captures, playback and reduced motion checks where relevant, smoke results and rollback target. Ask explicitly whether to release that version to the named production destination.
- Record reviewer, UTC time, decision, evidence links and exact revision in a PR review or external log. Link it from the spec. Changing the candidate invalidates approval. Keep credentials, signed URLs and raw provider receipts private.

A draft PR provides a review surface. The main branch publishes GitHub Pages, so merging requires production approval. Configure protected branches and required deployment reviewers separately for server-side enforcement.
