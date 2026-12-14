# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_wd0.1_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.417 [0.384, 0.460] | 0.086 [0.081, 0.101] | 0.500 · 0.220 | 0.492 · 0.146 | 0.500 · 0.090 | 0.488 · 0.224 | 0.656 · 0.055 |
| **small ResNet, mean pool** | 0.422 [0.379, 0.474] | 0.084 [0.081, 0.097] | 0.561 · 0.182 | 0.489 · 0.134 | 0.500 · 0.061 | 0.500 · 0.200 | 0.260 · 0.053 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.510 [0.456, 0.559] | 0.733 [0.692, 0.774] | 0.577 · 0.820 | 0.580 · 0.776 | 0.500 · 0.951 | 0.495 · 0.599 | 0.600 · 0.788 |
| **small ResNet, mean pool** | 0.502 [0.453, 0.549] | 0.721 [0.680, 0.765] | 0.564 · 0.829 | 0.660 · 0.797 | 0.500 · 0.788 | 0.495 · 0.603 | 0.499 · 0.757 |
