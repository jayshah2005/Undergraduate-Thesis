# Grapevine hyperspectral disease classification

Classify red blotch and leafroll-3 on Specim IQ leaf cut-outs (998 leaves, 4 varieties, 204 bands, 397–1004 nm). Labels are binary per disease; a leaf can have both, either, or neither (healthy). Each vine is one leaf from `vine_hsi.h5`.

---

## Dataset

| | |
|---|---|
| File | `vine_hsi.h5` (~4 GB) |
| Sensor | Specim IQ |
| Cubes | `(lines, bands, samples)` as stored in ENVI BIL |
| Bands | 204, 397–1004 nm (Specim IQ factory calibration, uneven ~3 nm steps) |
| Unit | one leaf cut-out (“vine”) |
| Labels | `red_blotch`, `leafroll3` (attrs on each vine group): the FINAL 2026 virus tests after retesting. 7 Vidal leaves differ from the interim labels, kept as `labelling/vine_hsi_interim_labels.h5`. How the labels were made and checked: [`labelling/`](labelling/) |
| Varieties | Baco, Cab Franc, Chardonnay, Vidal |

### Label distribution (overlapping positives; Healthy = neither)

| Variety | n | Red blotch | Leafroll | Healthy |
|---|---:|---|---|---|
| Baco | 248 | 135 (54.4%) | 107 (43.1%) | 59 (23.8%) |
| Cab Franc | 250 | 241 (96.4%) | 1 (0.4%) | 9 (3.6%) |
| Chardonnay | 250 | 88 (35.2%) | 122 (48.8%) | 90 (36%) |
| Vidal | 250 | 173 (69.2%) | 26 (10.4%) | 64 (25.6%) |
| **All** | **998** | **637** | **256** | **222** |

### Mutually exclusive status (sums to 100% per variety)

| Variety | Red blotch only | Leafroll only | Both | Healthy |
|---|---|---|---|---|
| Baco | 82 (33.1%) | 54 (21.8%) | 53 (21.4%) | 59 (23.8%) |
| Cab Franc | 240 (96%) | 0 (0%) | 1 (0.4%) | 9 (3.6%) |
| Chardonnay | 38 (15.2%) | 72 (28.8%) | 50 (20%) | 90 (36%) |
| Vidal | 160 (64%) | 13 (5.2%) | 13 (5.2%) | 64 (25.6%) |
| **All** | **520** | **139** | **117** | **222** |

Cab Franc has essentially no leafroll positives, so leafroll training and scoring leave that variety out (it is still used for red blotch).

`data analysis.ipynb` builds these tables with the small loader `vine_data.py`; the analyses below use `helpers/data.py`.

---

## Results

Results come in two sets. [`RESULTS.md`](RESULTS.md), set 1: balanced accuracy and AUPRC of every method at one setting for all folds (the one with the lowest validation loss, mean over seeds then folds), on each task, beside chance, the variety-only rule and logistic regression; no method is picked from the others. [`RESULTS_TUNED.md`](RESULTS_TUNED.md), set 2: every method tuned per fold on that fold's own validation row (built by `tuning_grid/score_grid.py`). Each category folder has its own `RESULTS.md` with both sets. [`ALL_RUNS.md`](ALL_RUNS.md) ranks every trained model by validation loss, and every run folder has its own `final_report.md` (balanced accuracy and AUPRC, per fold and per variety) and `metrics.md`. RESULTS.md, ALL_RUNS.md and the run reports are built from the saved predictions by `report_runs.py` (run from the repo root: `.venv/bin/python report_runs.py`). What is run and how it is scored: [`ANALYSIS_PLAN.md`](ANALYSIS_PLAN.md); the full sweep's queue lines: `tuning_grid/make_jobs.py`. Everything tried so far, kept or removed: [`TESTED.md`](TESTED.md).

The results pages show tables only. How their scores are computed:

- Each fold trains on 3 field rows, stops early on the next row (validation) and is tested on the held-out row. Each seed is scored alone on the 5 test rows pooled into one score; the pages show the mean ± SD (sample SD) over the 5 seeds. Logistic regression and the variety-only rule are single fits, so they show one value.
- **BA** (balanced accuracy): a leaf is called diseased at P ≥ 0.5; chance is 0.5 (variety: 0.25). **AUPRC**: chance is the share of diseased leaves.
- Until 2026-12-17 the pages showed the seed ensemble with 95% bootstrap intervals; the supervisor asked for mean ± SD over seeds instead. `extra_tests/` (single fits) still shows intervals.
- **Mean val. loss**: each seed's lowest validation loss, averaged over the seeds and then the 5 folds; set 1 picks each method's setting by it.
- **Pooled**: all 998 leaves, trained and scored, for every model and both diseases (pooled leafroll keeps Cab Franc, which has 1 leafroll leaf in 250).
- **Variety-only rule**: guesses a leaf's disease from its variety's disease rate alone. A pooled model has to beat it.

---

## Layout

Analyses are grouped by what they ask:

| path | what it is |
|---|---|
| [`variety_classification/`](variety_classification/) | predict a leaf's variety: logistic regression and a whole-leaf CNN, each with all 204 bands or RGB only |
| [`spectral_analysis/`](spectral_analysis/) | what the spectra look like: PCA by variety and by disease class, plus the poster's normalisation figure |
| [`disease_classification/`](disease_classification/) | detect a disease (leafroll, red blotch) within one variety and pooled over varieties: logistic regression and whole-leaf CNNs |
| [`moo_single_task_learning/`](moo_single_task_learning/) | one network with six outputs (4 varieties, red blotch, leafroll), with 8 ways to combine the six gradients |
| [`extra_tests/`](extra_tests/) | exploratory tests added outside the analysis plan (red-edge features, Sawyer et al.'s bands, the variety rule plus red edge), kept apart from the results pages |
| [`labelling/`](labelling/) | how `vine_hsi.h5` and its virus labels were built, and `review_labels.py` to check the labels by hand (lab sheets and raw data stay out of git) |

Shared code, in [`helpers/`](helpers/):

| file | what it is |
|---|---|
| `data.py` | leaf mean spectra (cached in `cache/`), whole-leaf cubes, leaf sizes, and which camera image each leaf came from. The cubes load from an uncompressed copy in `cache/cubes/` (3 s instead of 34 s for all 998 leaves). Build it with `.venv/bin/python -c "from helpers.data import build_cube_cache; build_cube_cache()"`, and rebuild it after any change to `vine_hsi.h5`; until then the cubes are read from the HDF5 again |
| `pca_common.py` | SNV, PCA, the R² test, variety names and colours |
| `cnn_common.py` | masked batch norm, mask erosion, canvas padding, augmentation, leaf pooling for the whole-leaf CNNs |
| `backbones.py` | the CNN backbones (own small CNN, small ResNet), chosen with `--backbone` |
| `log.py` | terminal + log-file output |
| `report_tables.py` | shared Markdown tables; the logistic-regression folders' reports use its `final_report.md` format (balanced accuracy, Δ vs logistic regression, Fold 1 (R1) … Fold 5 (R5)); the CNN run folders' reports come from `report_runs.py` |
| `diagram.py` | drawing pieces (cubes, boxes, arrows, legend) for the poster schematics: pipeline and the model architectures |
| `leaf_sources.csv` | leaf → camera image, matched by exact pixel values; read by `data.load_capture_ids` |

Evaluation: 5 folds by vineyard row, since neighbouring vines look alike. Fold k tests on row Rk of every variety, the next row is validation and the other 3 train. Disease models are scored by balanced accuracy, leafroll and red blotch separately.

Setup is in `requirements.txt`. Each folder's README says how to run it; scripts run with the repo's `.venv` from inside their folder. How code here is written: `.claude/skills/clean-analysis/`.
