# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.411 [0.300, 0.529] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet + CBAM, attention pool** | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] | 0.476 [0.394, 0.569] | 0.588 · 0.313 | 0.530 · 0.153 | 0.500 · 0.063 | 0.515 · 0.259 | 0.500 · 0.034 |
| **small ResNet + CBAM, mean pool** | 0.458 [0.415, 0.505] | 0.095 [0.088, 0.115] | 0.458 [0.397, 0.512] | 0.488 · 0.202 | 0.485 · 0.147 | 0.543 · 0.062 | 0.476 · 0.195 | 0.500 · 0.046 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.607 [0.533, 0.674] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.513 [0.462, 0.567] | 0.728 [0.687, 0.771] | 0.505 [0.449, 0.557] | 0.577 · 0.848 | 0.620 · 0.782 | 0.500 · 0.891 | 0.512 · 0.629 | 0.555 · 0.777 |
| **small ResNet + CBAM, mean pool** | 0.539 [0.486, 0.591] | 0.748 [0.711, 0.787] | 0.537 [0.477, 0.590] | 0.577 · 0.848 | 0.688 · 0.797 | 0.500 · 0.930 | 0.495 · 0.622 | 0.616 · 0.784 |

Fold k tests on row Rk of Vidal; the next row (R1 after R5) is validation and the other 3 train.
