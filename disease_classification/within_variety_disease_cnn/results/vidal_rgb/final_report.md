# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.411 [0.300, 0.529] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN, attention pool** | 0.480 [0.420, 0.541] | 0.085 [0.082, 0.099] | 0.411 [0.368, 0.458] | 0.638 · 0.294 | 0.473 · 0.146 | 0.500 · 0.068 | 0.500 · 0.169 | 0.667 · 0.057 |
| **CNN, mean pool** | 0.384 [0.371, 0.397] | 0.086 [0.084, 0.098] | 0.392 [0.355, 0.428] | 0.500 · 0.141 | 0.432 · 0.125 | 0.500 · 0.122 | 0.500 · 0.178 | 0.562 · 0.075 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.607 [0.533, 0.674] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.526 [0.474, 0.578] | 0.729 [0.691, 0.769] | 0.511 [0.457, 0.562] | 0.564 · 0.841 | 0.635 · 0.790 | 0.500 · 0.902 | 0.512 · 0.600 | 0.614 · 0.784 |
| **CNN, mean pool** | 0.515 [0.461, 0.569] | 0.736 [0.697, 0.776] | 0.512 [0.455, 0.565] | 0.564 · 0.850 | 0.620 · 0.788 | 0.500 · 0.938 | 0.506 · 0.610 | 0.583 · 0.784 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.
