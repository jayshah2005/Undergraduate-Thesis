# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.1_small_resnet`.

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
| **small ResNet, attention pool** | 0.389 [0.344, 0.445] | 0.083 [0.080, 0.097] | 0.525 · 0.218 | 0.436 · 0.132 | 0.500 · 0.061 | 0.500 · 0.412 | 0.521 · 0.047 |
| **small ResNet, mean pool** | 0.453 [0.382, 0.520] | 0.082 [0.078, 0.098] | 0.543 · 0.195 | 0.602 · 0.165 | 0.500 · 0.053 | 0.464 · 0.159 | 0.552 · 0.075 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.492 [0.441, 0.544] | 0.724 [0.682, 0.766] | 0.564 · 0.839 | 0.616 · 0.786 | 0.512 · 0.876 | 0.465 · 0.602 | 0.529 · 0.767 |
| **small ResNet, mean pool** | 0.503 [0.456, 0.549] | 0.735 [0.695, 0.776] | 0.603 · 0.843 | 0.648 · 0.783 | 0.500 · 0.942 | 0.499 · 0.624 | 0.500 · 0.781 |
