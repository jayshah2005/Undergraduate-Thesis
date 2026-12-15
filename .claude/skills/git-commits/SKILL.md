---
name: git-commits
description: Commit and branch message convention for this repo. Always follow when committing, staging, pushing or creating branches, including the nightly push script.
---

# Git commit & branch

Adapted from the user's general skill (github.com/jayshah2005/skills, issue 1) for this repo.

Only commit, push or create branches when the user asks. The user asked on 2026-11-28 for a push every
day, so the nightly run (`~/.local/bin/classification_daily_push.sh`, 23:30) is a standing request.
Nothing else is committed without being asked.

## Message format

`type[/scope[/subscope]][+scope]: summary`

- **Types (only these):** `feat` · `fix` · `refactor` · `chore`
  - No `style` or `docs` type: tidying is `refactor`, documentation is `chore/docs`.
  - In this repo: `feat` = a new model, analysis, script or report section; `fix` = a bug in code or a
    wrong number in a report; `refactor` = same outputs, cleaner code or text; `chore` = run outputs,
    regenerated reports, dependencies, ignore rules.
- **Scope:** from the allowlist below. Omit it only for a change across the whole repo.
- **Never invent a new scope.** If none fits, ask the user, then add it to the table.
- **Subscope** with `/` (`disease/cnn`); **combined scopes** with `+` when one commit truly spans two
  (`feat/moo+tuning: …`).
- **Summary:** lowercase first word, imperative, no trailing period, ≤ ~50 characters (hard limit ~60).
- One-line subject by default. Add a body only when the *why* is not obvious (blank line before it; use
  `git commit -F`). End every message with the attribution lines the session gives.

### Scope allowlist

| Scope | Use for |
|-------|---------|
| `variety` | `variety_classification/` (subscopes `cnn`, `logreg`) |
| `disease` | `disease_classification/` (subscopes `cnn`, `logreg`, `within`) |
| `moo` | `moo_single_task_learning/`: six-head model, aggregators, `run_moo.py` |
| `tuning` | `tuning_grid/`: grids, stage 2, `score_grid.py`, its RESULTS.md |
| `spectral` | `spectral_analysis/`: PCA, normalisation figure |
| `helpers` | `helpers/`: shared data, scoring, backbones, report tables |
| `results` | `make_results.py`, `report_runs.py`, the top-level RESULTS.md, RESULTS_TUNED.md, ALL_RUNS.md and the run folders' reports |
| `plan` | ANALYSIS_PLAN.md |
| `docs` | README, REPORT.md, TESTED.md, `references/` notes (`chore/docs`) |
| `labelling` | `labelling/` scripts only (the sheets and data are never committed) |
| `runs` | subscope for run outputs (configs, logs, final reports, tsv/json records): `chore/moo/runs` |
| `agents` | `.claude/skills`, `.claude/agents`, `.cursor/` |
| `gitignore` | `.gitignore` |
| `deps` | `requirements.txt` |

Need a new scope? Ask first, then add it here.

### Examples

```
feat/moo: add svd-pga and osnmf-pga aggregators
feat/tuning: add lr x weight decay x dropout grid
fix/moo: aggregate pga in float64
fix/tuning: write repo-relative paths in stage-2 records
refactor/helpers: one bootstrap for every model
chore/results: regenerate RESULTS.md with the rgb runs
chore/moo/runs: add runs finished by 2026-11-30
chore/docs: explain the variety-only rule's zero-width interval
feat/agents: add git commit skill
```

## Branches

`type/scope[-short-slug]`, with the same type and scope as the main commit (`feat/moo-pga-rank`).
The nightly push goes straight to `main`, as the user asked, so the public repo stays current.

## Atomic commits

One coherent change per commit. Split unrelated changes, and stage exact paths (`git add <paths>`), not
a blind `git add .`. The nightly script commits run outputs only, one `chore/<scope>/runs` commit per
folder. Code, docs and regenerated reports are left out for a hand-written commit; the script's log
lists them.

## Safety

- The repo is public. Never commit `*.xlsx`, `labelling/Data/`, `*.h5`, `*.pt`, `*.npz` (the user
  chose to keep these local), `.claude/settings.local.json`, secrets, or any file that names the home
  folder or the user's email.
- No history rewrite, force-push, `--no-verify`, or discarding unfamiliar files unless explicitly asked.
- Don't push unless asked (the nightly push is asked for). Don't change git config.
