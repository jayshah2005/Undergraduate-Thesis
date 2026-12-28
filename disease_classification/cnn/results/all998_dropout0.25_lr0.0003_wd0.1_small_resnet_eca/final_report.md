# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_dropout0.25_lr0.0003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.708 ± 0.018 | 0.443 ± 0.017 | 0.720 · 0.530 | 0.729 · 0.585 | 0.702 · 0.484 | 0.608 · 0.179 | 0.749 · 0.486 |
| **small ResNet + ECA, mean pool** | 0.701 ± 0.018 | 0.448 ± 0.006 | 0.708 · 0.523 | 0.694 · 0.578 | 0.699 · 0.491 | 0.625 · 0.212 | 0.739 · 0.478 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + ECA, attention pool** | 0.490 · 0.460 | 0.474 · 0.004 | 0.485 · 0.498 | 0.514 · 0.158 |
| **small ResNet + ECA, mean pool** | 0.511 · 0.450 | 0.451 · 0.005 | 0.512 · 0.511 | 0.487 · 0.114 |
