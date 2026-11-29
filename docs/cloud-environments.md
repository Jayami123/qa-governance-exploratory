# Cloud environments

How a Claude Code or Cursor cloud session finds this checkout and runs the repository check. The approach is Python first. There is no Node toolchain.

## Finding the checkout

- The session clones `Jayami123/qa-governance-exploratory` into its working directory. Work from the repository root, the directory that holds `AGENTS.md`.
- Work happens on dated branches (`feat/`, `chore/`, `docs/`). See `AGENTS.md`.

## Requirements

- Python 3.12 or newer, standard library only. Check with `python3 --version`.
- `git`, because the matrix check compares the working tree with the regenerated files.
- No `package.json`, `.nvmrc`, lockfile, `npm ci` or `pip install`. Phase 0 adds none of these.
- No Docker, no KVM, no product stack and no secrets. P7 CI never starts a product.

## Running the check

```bash
bash scripts/check.sh
```

The script runs, in order:

1. the unit tests in `tests/` (`python3 -m unittest discover -s tests -v`);
2. the matrix regeneration check against the repository;
3. the integrity checker against the repository;
4. both tools against the fixture repository in `tests/fixtures/good-repo`.

The same commands run in `.github/workflows/governance.yml`. The script's `PYTHON` variable selects another interpreter, for example `PYTHON=python3.12 bash scripts/check.sh`.

## Setup scripts

- Phase 0 adds no cloud setup script. The only requirements are `python3` and `git`, which a standard cloud image provides.
- If a setup script is added later, it must only install or verify Python and git, and it must call `scripts/check.sh` rather than duplicate its commands.

## Line endings

The tools read and write UTF-8 with LF line endings. Generated matrices are compared after normalising CRLF to LF, so a Windows checkout with `core.autocrlf` still passes. Commit LF files.

## Pitfalls

- The CI regeneration step fails if running the matrix generator changes anything under `products/`. Run `python3 tools/build_matrix.py` and commit the result, or fix the CSV.
- If GitHub Actions logs cannot be read in a session, say so in the report. The local check is still the evidence for what it covers, and a green run on the pull request is still needed for the gate.
