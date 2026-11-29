Decision: Two walkthroughs for a cold reader show the record's path: A follows real evidence to a HOLD call, and B follows a gated risk to a CONDITIONAL call while it stays visibly not green.
Evidence: README.md; quality-report/quality-report.md; policy/test-policy.md; products/cal/readiness.md; products/twenty/readiness.md
Confidence: High - each step names a file to open, and each file's contents were read when this walkthrough was written.
Scope: the five packs at the pins in governance/sources.json; about five minutes per walkthrough; no product is started.
Last verified: 2026-11-29 12:55 Asia/Colombo

# Reviewer walkthroughs

Read these in order if you have five minutes. Each step names the file to open and what to look for. Nothing here is a release approval.

## Walkthrough A: a HOLD that follows real evidence (Cal)

1. Open the [README](../README.md). Find the Cal row: HOLD, with the one-line reason.
2. Open [products/cal/readiness.md](../products/cal/readiness.md). The call cites its evidence list and gives the rule it followed. Find the reason: a confirmed defect in a password-reset token, headline only.
3. Open [governance/readiness-rule.md](readiness-rule.md). Check rule 1: a confirmed finding gives HOLD. The Cal call follows that rule.
4. Open [governance/findings-index.json](findings-index.json). Find the confirmed item. Its headline is the permitted wording; its detail is not in this repository.
5. Open [products/cal/tests.csv](../products/cal/tests.csv). Find the row for that item: outcome partial, and the residual gap is the same permitted wording.
6. Open [products/cal/coverage-matrix.md](../products/cal/coverage-matrix.md). Its counts are generated from the CSV; check that they match the readiness page.
7. Open [governance/scope.csv](scope.csv) and find the Cal charter rows (P7-CHARTER-001, -002, -007). Each shows where it stands.

What to conclude: the Cal call is HOLD because of evidence in the ledger, not because of a judgement. It would change only if the finding's proof state changed.

## Walkthrough B: a gated risk that stays visibly not green (Twenty sandbox)

1. Open the [README](../README.md). Find the Twenty row: CONDITIONAL. Note that this is not a pass.
2. Open [products/twenty/readiness.md](../products/twenty/readiness.md). Its conditions include running the four gated sandbox cases in an owner-run session.
3. Open [products/twenty/tests.csv](../products/twenty/tests.csv). Find the sandbox rows: outcome gated, implementation status gated. None is covered.
4. Open [products/twenty/coverage-matrix.md](../products/twenty/coverage-matrix.md). The gated count is its own line; no blended percentage is shown, so gated work cannot raise the covered count.
5. Open [products/twenty/risks.csv](../products/twenty/risks.csv) and find R-TW-SANDBOX. Its residual decision is "open; gated, not accepted", and its review trigger names the owner session.
6. Open [products/twenty/sessions/RUNBOOK-charter-tw-sandbox.md](../products/twenty/sessions/RUNBOOK-charter-tw-sandbox.md). It is a runbook for the owner. Nothing in it has been run; there is no session note.
7. Open [products/twenty/charters/charter-tw-sandbox.md](../products/twenty/charters/charter-tw-sandbox.md). Its status says "not run".

What to conclude: the sandbox risk is visibly not green in four places (readiness, tests, matrix, risk) and the record says so. A green governance workflow would not change that: it checks the documents, not the product.

## What a reviewer should not read into either walkthrough

- A HOLD or CONDITIONAL is a recommendation under the readiness rule. It is not a release decision, and it is not a risk acceptance.
- Design files (products/*/formal-design/) describe what must be tested. They are not coverage.
- A pass in a sibling repository is the sibling's own record. P7 cites it and does not re-run it.
