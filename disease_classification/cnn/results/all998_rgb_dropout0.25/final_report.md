# Disease CNN: CNN, all 998 leaves, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/all998_rgb_dropout0.25`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 |  |  |  |  |  |
| *variety-only rule* | 0.766 | 0.416 | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (RGB)* | 0.637 | 0.365 | 0.635 · 0.388 | 0.663 · 0.427 | 0.673 · 0.471 | 0.643 · 0.270 | 0.559 · 0.304 |
| **CNN, attention pool** | 0.678 ± 0.006 | 0.382 ± 0.015 | 0.688 · 0.467 | 0.639 · 0.518 | 0.709 · 0.495 | 0.623 · 0.277 | 0.689 · 0.401 |
| **CNN, mean pool** | 0.682 ± 0.007 | 0.398 ± 0.024 | 0.677 · 0.464 | 0.644 · 0.514 | 0.736 · 0.514 | 0.627 · 0.271 | 0.662 · 0.394 |

**Per variety** (BA · AUPRC)

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.501 · 0.440 | 0.396 · 0.006 | 0.463 · 0.471 | 0.514 · 0.108 |
| **CNN, attention pool** | 0.474 · 0.375 | 0.418 · 0.005 | 0.485 · 0.443 | 0.516 · 0.135 |
| **CNN, mean pool** | 0.471 · 0.405 | 0.420 · 0.005 | 0.494 · 0.452 | 0.503 · 0.144 |
