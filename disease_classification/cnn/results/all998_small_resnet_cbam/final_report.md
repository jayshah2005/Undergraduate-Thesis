# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/cnn/results/all998_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 | 0.377 | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **small ResNet + CBAM, attention pool** | 0.705 ± 0.025 | 0.434 ± 0.028 | 0.729 · 0.509 | 0.719 · 0.611 | 0.683 · 0.461 | 0.609 · 0.182 | 0.743 · 0.436 |
| **small ResNet + CBAM, mean pool** | 0.681 ± 0.014 | 0.406 ± 0.019 | 0.736 · 0.528 | 0.655 · 0.572 | 0.617 · 0.448 | 0.617 · 0.200 | 0.749 · 0.440 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **small ResNet + CBAM, attention pool** | 0.506 · 0.405 | 0.467 · 0.004 | 0.473 · 0.500 | 0.540 · 0.139 |
| **small ResNet + CBAM, mean pool** | 0.505 · 0.394 | 0.456 · 0.005 | 0.455 · 0.469 | 0.500 · 0.128 |
