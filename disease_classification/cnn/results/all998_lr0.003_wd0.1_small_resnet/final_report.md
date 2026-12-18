# Disease CNN: small ResNet, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_lr0.003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet, attention pool** | 0.692 ± 0.019 | 0.455 ± 0.017 | 0.716 · 0.516 | 0.693 · 0.630 | 0.710 · 0.514 | 0.626 · 0.293 | 0.688 · 0.400 |
| **small ResNet, mean pool** | 0.689 ± 0.015 | 0.430 ± 0.041 | 0.723 · 0.513 | 0.725 · 0.567 | 0.640 · 0.477 | 0.618 · 0.228 | 0.715 · 0.434 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet, attention pool** | 0.497 · 0.498 | 0.466 · 0.004 | 0.480 · 0.496 | 0.497 · 0.114 |
| **small ResNet, mean pool** | 0.506 · 0.442 | 0.461 · 0.006 | 0.487 · 0.492 | 0.517 · 0.116 |
