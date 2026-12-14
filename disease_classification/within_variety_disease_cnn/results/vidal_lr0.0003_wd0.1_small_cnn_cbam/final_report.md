# Disease CNN: CNN + CBAM, Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.412 · 0.120 | 0.530 · 0.272 | 0.255 · 0.054 | 0.589 · 0.279 | 0.458 · 0.046 |
| **CNN + CBAM, attention pool** | 0.479 [0.409, 0.552] | 0.097 [0.082, 0.154] | 0.517 · 0.150 | 0.432 · 0.157 | 0.574 · 0.132 | 0.476 · 0.201 | 0.500 · 0.833 |
| **CNN + CBAM, mean pool** | 0.525 [0.453, 0.598] | 0.119 [0.105, 0.169] | 0.510 · 0.201 | 0.534 · 0.190 | 0.521 · 0.196 | 0.551 · 0.285 | 0.823 · 0.306 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.581 · 0.869 | 0.616 · 0.825 | 0.589 · 0.855 | 0.494 · 0.704 | 0.506 · 0.761 |
| **CNN + CBAM, attention pool** | 0.502 [0.456, 0.547] | 0.718 [0.684, 0.763] | 0.616 · 0.865 | 0.500 · 0.724 | 0.499 · 0.860 | 0.439 · 0.593 | 0.587 · 0.756 |
| **CNN + CBAM, mean pool** | 0.511 [0.454, 0.565] | 0.737 [0.699, 0.789] | 0.588 · 0.884 | 0.509 · 0.741 | 0.528 · 0.861 | 0.491 · 0.602 | 0.511 · 0.725 |
