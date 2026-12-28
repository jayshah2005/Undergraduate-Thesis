# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_dropout0.25_wd0.0001_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.693 ± 0.019 | 0.421 ± 0.011 | 0.725 · 0.505 | 0.723 · 0.610 | 0.624 · 0.451 | 0.625 · 0.235 | 0.747 · 0.438 |
| **small ResNet + ECA, mean pool** | 0.713 ± 0.015 | 0.446 ± 0.015 | 0.737 · 0.545 | 0.703 · 0.588 | 0.712 · 0.500 | 0.598 · 0.195 | 0.752 · 0.476 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + ECA, attention pool** | 0.493 · 0.420 | 0.475 · 0.005 | 0.459 · 0.480 | 0.529 · 0.120 |
| **small ResNet + ECA, mean pool** | 0.512 · 0.440 | 0.465 · 0.005 | 0.495 · 0.511 | 0.541 · 0.140 |
