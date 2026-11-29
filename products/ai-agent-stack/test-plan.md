Decision: The AI agent stack test plan maps the sampled P4 cases to execution rows only after a P4 run outcome is read; until then every row stays source-present.
Evidence: products/ai-agent-stack/tests.csv; products/ai-agent-stack/coverage-matrix.md; governance/sources.json
Confidence: Medium - the plan repeats the CSV's own states and the cited runs' scope; no run outcome is claimed.
Scope: P4 v1.0.0 (8963e13); the 16 sampled rows; harness v0.6.14 for any owner-run stack; no P4 product is started in P7.
Last verified: 2026-11-29 13:30 Asia/Colombo

# AI agent stack: test plan

## Step 1: read the outcome of a cited run

For each of the two cited runs (governance/sources.json, suites.ai-agent-mcp-eval-suite.runs), read the job log the P4 doc names and record which catalogue cases it actually ran. Only a case whose outcome is read from the run can move to execution-evidence.

## Step 2: map sampled cases

For each sampled row, the mapping goes into tests.csv with its run ID as evidence. A row that the log does not show stays source-present.

## Step 3: owner-run sessions

The approval-path charter (products/ai-agent-stack/charters/) covers the approval family on a harness stack the maintainer runs. Its runbook is in products/ai-agent-stack/sessions/.

## What this plan does not do

- It does not start any P4 product or the harness.
- It does not restate P4's pass counts; they stay the P4 suite's own record.
