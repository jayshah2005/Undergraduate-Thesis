---
name: clean-analysis
description: >-
  Write and refactor the analysis code in this repo (variety_classification/,
  spectral_analysis/, disease_classification/, helpers/); require readable,
  well-documented scripts a newcomer can follow and the shared report format.
  Use when creating or editing any script, README or report in the repo.
---

# Analysis code

## Layout

- Shared code lives in the `helpers/` package: `data.py`, `log.py`, `pca_common.py`, `cnn_common.py`, `diagram.py`, `report_tables.py`, `leaf_sources.csv`. Helpers import each other relatively (`from .data import …`).
- Scripts put the repo root on `sys.path` (`ROOT = HERE.parents[1]`) and import `from helpers.<module> import …`. Code from a sibling folder (e.g. `disease_classification/logistic_regression`) is added to `sys.path` by folder.
- Analysis code reads `vine_hsi.h5` only through `helpers/data.py`, never through `vine_data.py` (kept for `data analysis.ipynb`).
- One topic folder per kind of work: `variety_classification/`, `spectral_analysis/`, `disease_classification/`. New helpers go in `helpers/`, not in a topic folder.
- Leaf means are cached in `cache/` at the repo root.

## Code a newcomer can follow

- Comments and docstrings follow `commenting-python` (`.claude/skills/commenting-python/SKILL.md`).
- How to run a script lives in that folder's README, not a long module docstring.
- One question per folder. Name the folder after that question.
- `main()` is a table of contents: logging → load → compute → write files. No math in `main()`.

## Logs vs logic

- Computation returns values. It never prints and never writes logs.
- Logging uses `helpers/log.py` `get_logger`, set up once in `main()`.
- Keep output short. Analysis and report scripts print one line and keep no log file. Only training keeps a log (latest run, one line per seed or arm), and passing checks stay silent. Never copy a report into a log, or write a file nothing reads.
- Reports and figures are separate functions, called after `compute()`.
- `logs/`, `results/`, `figures/` stay separate.

## Result files

Since 2026-12-02 the user wants to see how high balanced accuracy (BA) and AUPRC go, first; the planned comparisons come second.

- `RESULTS.md` (repo root, `report_runs.py`): per task, BA and AUPRC of the one model with the lowest mean validation loss (no per-row mixing of models), beside chance, the variety-only rule, logistic regression and the highest test score (labelled optimistic); then each task's top 10 by validation loss and top 5 by test score. `ALL_RUNS.md`: every model ranked by validation loss. Each category folder (`variety_classification/`, `disease_classification/`, `moo_single_task_learning/`) gets its own `RESULTS.md` (its models only, same rule) and `CONFIGURATIONS.md` (what was trained, read from the run folders), from the same script. `COMPARISONS.md` (`make_results.py`): the planned comparisons with ✓/✗.
- Every CNN run folder (variety, disease, within-variety, MOO; plan and tuning grid) gets `final_report.md` and `metrics.md` from `report_runs.py`, never from a per-folder script, so a number is the same on every page. Logistic-regression folders keep their own reports (`report_tables.py`).

CNN `final_report.md` format:

- Title `# <Variety CNN|Disease CNN|Six-head CNN (MOO)>: <network>, <leaves>, <bands>`; then the training setting in words, what finished (seeds × folds per model), and how to read it.
- One `##` section per task, e.g. `## Red blotch, pooled, all 998 leaves (637 + / 361 −)`. Leafroll and red blotch are always scored separately, never averaged into one number.
- Each section: `model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold k (Rk): BA · AUPRC …`, with *chance*, *variety-only rule* (pooled) and *logistic regression* as italic reference lines, then the folder's models in bold. Then `fold_note`, then per variety (BA · AUPRC) for pooled sets.
- `metrics.md`: accuracy, sensitivity (= recall), specificity, precision, F1 with 95% intervals and the confusion counts (variety: accuracy, per-variety recall and precision, confusion matrix).
- Same names everywhere: `logistic regression`, `CNN, mean pool`, `CNN, attention pool`; another backbone uses its `helpers/backbones.LABEL`, e.g. `small ResNet, mean pool`. Three decimals, intervals as `[lo, hi]`.
- Folds are named `Fold k (Rk)`, never `Rk` alone: each variety has its own rows R1–R5, so a pooled fold tests several field rows.

## Numbers

- PyTorch on the GPU for math (PCA, SNV, sums of squares, permutations). NumPy only at the I/O / plot boundary, with a one-line why.
- Spectral PCA is SNV first unless the user asks for raw.
- Average leaf pixels, then SNV the 204-vector, then PCA. Do not SNV each pixel first.

## Checklist

- [ ] Shared code imported from `helpers/`; nothing imports `vine_data.py`
- [ ] File + function docstrings; non-obvious decisions have a why comment
- [ ] Computation silent; logs only from `main()`
- [ ] Folder named for the question it answers
- [ ] Every run folder has `final_report.md` and `metrics.md` (rerun `report_runs.py` after new runs)
