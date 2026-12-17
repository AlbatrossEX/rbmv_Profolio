# Notes for Claude

This is a public replication of the paper "Risk-Budgeted Mean-Variance Portfolios". README.md is its front page.

## Keep README.md in sync

After any major change (new or removed script/module, new CLI flag or example, changed outputs, changed assumptions, new results, changed dependencies), update README.md in the same piece of work. A Stop hook (`.claude/settings.json` → `scripts/readme_guard.py`) reminds you when code changed more than README did.

When updating README.md:
- Edit only the sections the change affects; keep the existing structure and tone.
- Report only numbers that a script in this repo actually produced. Never copy numbers from the paper as if they were ours.
- Keep math in GitHub math blocks (```math) or `$...$`, readable as rendered formulas.
- Keep the "Assumptions the paper leaves open" list complete when a modelling choice changes.
- Update the repository tree when files are added, moved or removed.
- Never mention employer names, internal data or anything in files ignored by `.gitignore`.
