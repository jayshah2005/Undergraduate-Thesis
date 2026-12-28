# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_dropout0.25_lr0.003_wd0.1_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.681 ± 0.016 | 0.443 ± 0.034 | 0.704 · 0.507 | 0.723 · 0.615 | 0.629 · 0.485 | 0.604 · 0.247 | 0.705 · 0.398 |
| **small ResNet + CBAM, mean pool** | 0.681 ± 0.032 | 0.435 ± 0.019 | 0.723 · 0.511 | 0.719 · 0.610 | 0.622 · 0.474 | 0.598 · 0.206 | 0.684 · 0.413 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + CBAM, attention pool** | 0.507 · 0.502 | 0.459 · 0.005 | 0.450 · 0.488 | 0.516 · 0.121 |
| **small ResNet + CBAM, mean pool** | 0.508 · 0.412 | 0.461 · 0.005 | 0.485 · 0.519 | 0.513 · 0.121 |
