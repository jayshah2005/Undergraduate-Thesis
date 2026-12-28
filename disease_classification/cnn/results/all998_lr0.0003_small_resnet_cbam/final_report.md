# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_lr0.0003_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.702 ± 0.016 | 0.436 ± 0.028 | 0.745 · 0.546 | 0.707 · 0.564 | 0.687 · 0.488 | 0.590 · 0.182 | 0.734 · 0.459 |
| **small ResNet + CBAM, mean pool** | 0.701 ± 0.029 | 0.422 ± 0.038 | 0.714 · 0.502 | 0.718 · 0.572 | 0.666 · 0.494 | 0.613 · 0.206 | 0.743 · 0.422 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + CBAM, attention pool** | 0.501 · 0.445 | 0.471 · 0.004 | 0.475 · 0.496 | 0.497 · 0.117 |
| **small ResNet + CBAM, mean pool** | 0.514 · 0.433 | 0.457 · 0.004 | 0.495 · 0.496 | 0.501 · 0.109 |
