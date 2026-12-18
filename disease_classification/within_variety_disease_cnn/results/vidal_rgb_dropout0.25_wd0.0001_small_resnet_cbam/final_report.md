# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_wd0.0001_small_resnet_cbam`.

**What finished.**

- Leafroll, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet + CBAM, attention pool** | 0.471 ± 0.030 | 0.115 ± 0.020 | 0.496 · 0.202 | 0.469 · 0.153 | 0.506 · 0.158 | 0.546 · 0.271 | 0.500 · 0.050 |
| **small ResNet + CBAM, mean pool** | 0.483 ± 0.034 | 0.103 ± 0.029 | 0.500 · 0.279 | 0.473 · 0.152 | 0.492 · 0.065 | 0.498 · 0.204 | 0.500 · 0.052 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.521 ± 0.010 | 0.735 ± 0.008 | 0.601 · 0.852 | 0.627 · 0.800 | 0.500 · 0.848 | 0.518 · 0.618 | 0.538 · 0.779 |
| **small ResNet + CBAM, mean pool** | 0.511 ± 0.016 | 0.726 ± 0.016 | 0.568 · 0.848 | 0.636 · 0.781 | 0.505 · 0.881 | 0.497 · 0.609 | 0.536 · 0.781 |
