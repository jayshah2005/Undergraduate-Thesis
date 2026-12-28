# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_lr0.0003_wd0.1_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + ECA, attention pool** | 0.702 ± 0.026 | 0.428 ± 0.037 | 0.741 · 0.534 | 0.683 · 0.577 | 0.696 · 0.486 | 0.601 · 0.177 | 0.744 · 0.476 |
| **small ResNet + ECA, mean pool** | 0.706 ± 0.012 | 0.424 ± 0.015 | 0.738 · 0.534 | 0.698 · 0.583 | 0.687 · 0.507 | 0.634 · 0.201 | 0.748 · 0.455 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + ECA, attention pool** | 0.516 · 0.438 | 0.467 · 0.004 | 0.492 · 0.491 | 0.529 · 0.144 |
| **small ResNet + ECA, mean pool** | 0.485 · 0.396 | 0.455 · 0.005 | 0.506 · 0.504 | 0.516 · 0.127 |
