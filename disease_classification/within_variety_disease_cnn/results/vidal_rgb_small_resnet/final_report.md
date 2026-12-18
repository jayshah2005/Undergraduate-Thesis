# Disease CNN: small ResNet, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet`.

**What finished.**

- Leafroll, small ResNet, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet, attention pool** | 0.446 ± 0.037 | 0.094 ± 0.015 | 0.484 · 0.233 | 0.489 · 0.122 | 0.466 · 0.139 | 0.508 · 0.173 | 0.515 · 0.149 |
| **small ResNet, mean pool** | 0.457 ± 0.043 | 0.091 ± 0.007 | 0.501 · 0.241 | 0.493 · 0.129 | 0.500 · 0.113 | 0.499 · 0.225 | 0.562 · 0.064 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet, attention pool** | 0.516 ± 0.012 | 0.730 ± 0.009 | 0.585 · 0.826 | 0.607 · 0.758 | 0.528 · 0.872 | 0.505 · 0.618 | 0.535 · 0.768 |
| **small ResNet, mean pool** | 0.496 ± 0.028 | 0.728 ± 0.010 | 0.568 · 0.832 | 0.570 · 0.774 | 0.512 · 0.876 | 0.519 · 0.620 | 0.512 · 0.744 |
