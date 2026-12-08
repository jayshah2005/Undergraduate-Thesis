# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.411 [0.300, 0.529] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.408 [0.346, 0.466] | 0.084 [0.080, 0.101] | 0.385 [0.342, 0.425] | 0.404 · 0.309 | 0.458 · 0.109 | 0.500 · 0.068 | 0.500 · 0.194 | 0.594 · 0.055 |
| **small ResNet, mean pool** | 0.450 [0.438, 0.463] | 0.086 [0.084, 0.100] | 0.405 [0.367, 0.442] | 0.500 · 0.183 | 0.500 · 0.113 | 0.500 · 0.061 | 0.500 · 0.189 | 0.625 · 0.097 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.607 [0.533, 0.674] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.494 [0.449, 0.536] | 0.739 [0.698, 0.780] | 0.529 [0.473, 0.581] | 0.564 · 0.826 | 0.583 · 0.772 | 0.524 · 0.905 | 0.478 · 0.613 | 0.544 · 0.784 |
| **small ResNet, mean pool** | 0.500 [0.454, 0.546] | 0.742 [0.702, 0.781] | 0.524 [0.466, 0.576] | 0.577 · 0.842 | 0.568 · 0.802 | 0.500 · 0.956 | 0.530 · 0.621 | 0.558 · 0.780 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.
