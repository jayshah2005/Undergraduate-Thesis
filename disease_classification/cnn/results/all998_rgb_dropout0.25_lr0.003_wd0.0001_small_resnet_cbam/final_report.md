# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet + CBAM, attention pool** | 0.697 ± 0.007 | 0.399 ± 0.025 | 0.674 · 0.457 | 0.673 · 0.574 | 0.741 · 0.502 | 0.634 · 0.262 | 0.732 · 0.416 |
| **small ResNet + CBAM, mean pool** | 0.691 ± 0.005 | 0.396 ± 0.027 | 0.712 · 0.471 | 0.652 · 0.537 | 0.738 · 0.517 | 0.632 · 0.327 | 0.672 · 0.378 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet + CBAM, attention pool** | 0.490 · 0.395 | 0.422 · 0.005 | 0.475 · 0.452 | 0.542 · 0.147 |
| **small ResNet + CBAM, mean pool** | 0.465 · 0.403 | 0.411 · 0.005 | 0.490 · 0.447 | 0.543 · 0.155 |
