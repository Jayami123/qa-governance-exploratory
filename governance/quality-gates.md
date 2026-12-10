Decision: Each repository's gates are listed from its live workflow files as read on 2026-11-29 (the P3 row on 2026-12-10); a green workflow is a check result, not a release approval.
Evidence: governance/sources.json; .github/workflows/governance.yml; https://github.com/Jayami123/qa-governance-exploratory/actions/runs/46235205334
Confidence: High - the job inventory was read from the workflow files on the sibling mains pinned in governance/sources.json; what each job proves is read from its name and trigger only.
Scope: the seven sibling repositories at the pins in governance/sources.json (P3 at 4f04420), plus P7 itself; no product is started and no product secret is used by P7.
Last verified: 2026-12-10 08:36 Asia/Colombo

# Quality gates

## Entry and exit

- Entry: a change is ready when its branch is pushed, its PR is open and the governance job runs on its head.
- Exit: every required job for the change is green on the same head. A red job on that head blocks the exit; a retry on a different head does not count.
- Escalation: a red job that cannot be diagnosed from its logs goes to the maintainer with the run ID. Escalation does not change any row's outcome.
- A green workflow is not a release approval. Release, readiness and risk acceptance are owner decisions recorded in governance/decisions.md.

## P7 itself

| Workflow | Trigger | Jobs | Gates |
| --- | --- | --- | --- |
| governance | pull_request, push to main | governance checks | unit tests, matrix regeneration with no diff, integrity checker |

## Sibling inventory (read from each repository's main)

Each row lists the workflow file, its name and triggers, and its job IDs as declared. Jobs that run product stacks are not run by P7.

| Repo (pin) | Workflow file | Name | Triggers | Jobs |
| --- | --- | --- | --- | --- |
| playwright-e2e-ci-framework (P1) | e2e.yml | E2E | workflow_call | changes, lint, structural, cal-chromium, merge-reports, cal-self-hosted, documenso-self-hosted, twenty-chromium, medusa-self-hosted, visual |
| playwright-e2e-ci-framework (P1) | p1-e2e.yml | P1 E2E | pull_request, push, schedule, workflow_dispatch | e2e, nightly-alert, pages-build, pages-deploy |
| playwright-e2e-ci-framework (P1) | pr-title.yml | PR title | pull_request | semantic-title |
| api-webhook-db-test-suite (P2) | ci.yml | ci | pull_request, push, workflow_dispatch | changes, api, env-check, p2-cal, p2-doc, p2-med, p2-tw, gate |
| api-webhook-db-test-suite (P2) | p2-doc-serial.yml | p2-doc-serial | schedule, workflow_dispatch | doc-serial |
| api-webhook-db-test-suite (P2) | tw-study.yml | tw-study | schedule, workflow_dispatch | tw-study |
| mobile-appium-wdio-suite (P3, 4f04420) | pr.yml | pr | pull_request, push | check, p3-foundation-spike, p3-ot-smoke, p3-af-smoke, p3-bw-smoke, and lane jobs prefixed p3-ot-l, p3-af-l and p3-bw-l (some with matrices; see file) |
| ai-agent-mcp-eval-suite (P4) | pr.yml | pr | pull_request, push | stub, l1 and l2 lanes, l3 lanes (see file) |
| ai-agent-mcp-eval-suite (P4) | nightly.yml | nightly-gemma | schedule, workflow_dispatch | l4-openclaw-full, gemma, gemma-measured-mattermost |
| appsec-devsecops-pipeline (P5) | ci.yml | ci | pull_request, push, workflow_dispatch | changes, foundation, p5-cal, p5-doc, p5-med, p5-tw, p5-tw-iso, p5-x, p5-scans, gate |
| appsec-devsecops-pipeline (P5) | p5-zap-nightly.yml | p5-zap-nightly | workflow_call, workflow_dispatch | plan, zap-control, zap-cal, zap-doc, zap-med, zap-tw |
| k6-load-concurrency-suite (P6) | gate.yml | gate | workflow_dispatch, pull_request, push | detect, gate-selftest, ab-cal, ab-medusa, aa-cal, aa-medusa |
| k6-load-concurrency-suite (P6) | perf.yml | perf | pull_request, push, workflow_dispatch, schedule | medusa and cal and documenso and twenty smoke, races, observability, selftests, invariants (see file) |
| k6-load-concurrency-suite (P6) | soak.yml | soak | workflow_dispatch, schedule | cal-soak, medusa-soak, documenso-soak |
| qa-portfolio-harness (harness) | ci.yml | CI | pull_request, push | lint-workflows, build |
| qa-portfolio-harness (harness) | p4-adapters.yml | P4 adapters | workflow_dispatch, pull_request | p4-stack |

## Notes

- P3 (mobile-appium-wdio-suite) is in the table at its pin: its single workflow is read from the pinned file, and its jobs run Android emulators, which P7 never starts. P7 does not gate it and gives it no readiness call (see governance/decisions.md, D-17).
- The governance job in this repository is the only job P7 owns. Sibling jobs are cited, not re-run.
