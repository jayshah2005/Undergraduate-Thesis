# Disease CNN: small ResNet + ECA, all 998 leaves, RGB

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_lr0.003_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **small ResNet + ECA, attention pool** | 0.675 ± 0.017 | 0.401 ± 0.026 | 0.669 · 0.453 | 0.648 · 0.554 | 0.733 · 0.526 | 0.618 · 0.308 | 0.667 · 0.393 |
| **small ResNet + ECA, mean pool** | 0.690 ± 0.009 | 0.415 ± 0.021 | 0.703 · 0.462 | 0.645 · 0.553 | 0.728 · 0.516 | 0.635 · 0.306 | 0.692 · 0.385 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **small ResNet + ECA, attention pool** | 0.474 · 0.419 | 0.415 · 0.005 | 0.478 · 0.448 | 0.501 · 0.147 |
| **small ResNet + ECA, mean pool** | 0.484 · 0.428 | 0.416 · 0.005 | 0.497 · 0.462 | 0.518 · 0.133 |
