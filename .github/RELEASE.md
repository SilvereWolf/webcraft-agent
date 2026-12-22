# Review Webcraft before publishing

Production is GitHub Pages from `main` under `/docs`. Webcraft may prepare a branch and open a PR. Only the human owner may approve an environment. Agents must never approve, merge, edit protections to release a change, or use the owner's credentials for release decisions.

```mermaid
flowchart TD
    PR[Pull request to main] --> S[Build and test the proposed merge in webcraft-staging]
    S -->|Fail| F[Fix and push a new revision]
    F --> PR
    S -->|Pass| E[Inspect the diff, test log, preview, screenshots and tree IDs]
    E --> R{Owner approves webcraft-review?}
    R -->|No| F
    R -->|Yes| V[Verify GitHub review record and required checks]
    V --> M[Independent PR review and merge]
    M --> T[Compare merged tree to reviewed tree]
    T --> P{Owner approves github-pages?}
    P -->|Mismatch or reject| H[Hold production and open a correction PR]
    H --> PR
    P -->|Match and approve| D[Publish and verify the live site]
```

## Owner checklist

1. Open **Actions → Webcraft release review** for the current PR head. Inspect the complete diff, especially workflow changes. Download the run's staging archive from the summary. Each run serves the chart on an isolated loopback server and discards the server after testing. The archive is an offline preview for 30 days. It does not publish a second site.
2. Check the digest against the summary, then inspect `revision.txt`, `tests.txt`, `desktop.png` and `mobile.png`. On macOS, run `shasum -a 256 -c SHA256SUMS` in the extracted folder. Inspect untrusted HTML in isolation. If evidence is missing, expired or wrong, reject and request a new run. Verify the SHA and proposed merge tree before approving **webcraft-review** in **Review deployments**. Record the SHA and decision in the review comment.
3. Require an independent PR review. The author cannot approve their own PR. A new revision needs fresh evidence. For an owner-authored PR, another trusted reviewer with write access is needed. A separately authored PR allows the owner to review it.
4. After merge, open **Actions → pages build and deployment**. Verify the pending commit and compare its tree with the reviewed repository tree using `gh api repos/SilvereWolf/webcraft-agent/git/commits/COMMIT_SHA --jq .tree.sha`. The merge SHA can differ, the tree must match. Verify the target and previous working deployment. Approve **github-pages** only for an exact match. Reject mismatches and correct them through a new PR.
5. Check the published chart and playback. Revert through the same review path for rollback. Never approve an old pending run after a newer candidate supersedes it.

## Trust boundary

The staging workflow requests read access only and contains no publishing job. Repository settings enforce required checks, independent review and deployment reviewers. The owner can still change repository settings. Keep the owner's GitHub credentials out of unattended Webcraft sessions. Use a separate contributor identity with no administration, deployment approval or workflow editing permission. GitHub authenticates accounts and cannot tell who is using a shared token or whether a reviewer inspected each file.

## Verify the PR identity

For a Webcraft draft, check the PR author is the installed Webcraft GitHub App. The contributor who prepared the branch can differ from the bot that opened the PR. Match the staging run to this PR number and its current head SHA before using the evidence. Reject artifacts from a different branch, revision or attempt.

The app needs pull request write access and read access to Actions, repository contents and metadata. Keep it scoped to this repository. Leave deployment, administration, workflow editing and code writes disabled. Reserve both environment decisions for SilvereWolf and keep administrator bypass disabled.
