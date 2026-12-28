# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet + CBAM, attention pool** | 0.701 ± 0.009 | 0.397 ± 0.021 | 0.692 · 0.462 | 0.683 · 0.562 | 0.742 · 0.535 | 0.615 · 0.238 | 0.730 · 0.390 |
| **small ResNet + CBAM, mean pool** | 0.692 ± 0.010 | 0.382 ± 0.016 | 0.713 · 0.464 | 0.662 · 0.561 | 0.717 · 0.495 | 0.620 · 0.245 | 0.708 · 0.390 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet + CBAM, attention pool** | 0.489 · 0.394 | 0.441 · 0.005 | 0.487 · 0.456 | 0.502 · 0.125 |
| **small ResNet + CBAM, mean pool** | 0.463 · 0.362 | 0.437 · 0.005 | 0.482 · 0.441 | 0.529 · 0.151 |
