# Summary box (contract)

Every governed document must open with a five-line summary box (plan section 04). The checker, `tools/check_integrity.py`, enforces this contract. This file is documentation under `docs/`, so it is not itself a governed document.

Governed documents are every `.md` under `policy/`, `governance/`, `defects/`, `rca/` and `products/` (plan section 12).

## The five lines

The box is the first thing in the file. Only blank lines may come before it: no heading, no front matter. Each line starts with its label, a colon and a space, followed by non-empty text. The labels appear in this order.

| Label | Must contain | Checked by the tool |
| --- | --- | --- |
| `Decision:` | The one-sentence conclusion or recommendation. It is a recommendation unless an owner decision is recorded in `decisions.md`. | Non-empty. |
| `Evidence:` | The 1 to 3 strongest sources, separated by `;`. Each source is a run ID, release asset, ledger row or pinned test. | Every item must resolve (see below). |
| `Confidence:` | `High`, `Medium` or `Low`, then a short reason. Uncertainty raises investigation priority, never asserted severity. | Must start with one of the three levels and give a reason. |
| `Scope:` | Product, version pin, suites, and what is excluded. No universal claim beyond the pin. | Non-empty. |
| `Last verified:` | Date and time zone of the last evidence check, in the form `YYYY-MM-DD HH:MM Asia/Colombo`. | Must match that form. |

## Evidence items that must resolve

Phase 0 accepts three kinds of item. Anything else fails the check.

- **Run link:** `https://github.com/<repository>/actions/runs/<id>`. The run ID must appear in the `runs` inventory of `governance/sources.json`.
- **Release link:** `https://github.com/<repository>/releases/tag/<tag>`. The tag must appear in the `releases` inventory. Phase 0 has no releases.
- **Ledger row:** `ledger:<csv path>#<case_id>`. The CSV must exist and contain that `case_id`.
- **Local path:** a repository-relative path that exists. It must not be absolute and must not leave the repository.

Other external links are not accepted in evidence, because the gating check runs offline. Suite references are a Phase 1 addition.

## Other rules the checker enforces

- Relative Markdown links in governed documents and in `README.md` must resolve.
- A count stated in a governed document or in `README.md` must carry a count marker. The checker compares the marker with the CSV it names. An unmarked count is not checked, so authors should not write one.
- Embargoed IDs (listed in `governance/embargo-ids.json`) appear only as an ID-and-status row, and nowhere else. The phrase "reported privately" is not allowed in governed documents.
- CSV ledgers never carry an embargoed ID.

## Example

```text
Decision: Phase 0 skeleton is in place; this document makes no readiness call.
Evidence: governance/sources.json; https://github.com/Jayami123/qa-governance-exploratory/actions/runs/1234567
Confidence: High - the checks are mechanical and the evidence is the repository itself.
Scope: repository skeleton only; no product, no suite, no version pin.
Last verified: 2026-11-29 11:40 Asia/Colombo
```

Count marker syntax, for use in a governed document:

```text
<!-- count: products/<product>/tests.csv outcome=covered = 3 -->
```
