# Disease CNN: small ResNet + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca`.

**What finished.**

- Leafroll, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, small ResNet + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, small ResNet + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **small ResNet + ECA, attention pool** | 0.485 ± 0.075 | 0.129 ± 0.048 | 0.475 · 0.241 | 0.500 · 0.161 | 0.534 · 0.083 | 0.561 · 0.258 | 0.562 · 0.072 |
| **small ResNet + ECA, mean pool** | 0.438 ± 0.042 | 0.095 ± 0.021 | 0.511 · 0.234 | 0.486 · 0.214 | 0.506 · 0.129 | 0.501 · 0.187 | 0.513 · 0.049 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + ECA, attention pool** | 0.489 ± 0.014 | 0.722 ± 0.014 | 0.569 · 0.832 | 0.571 · 0.782 | 0.500 · 0.840 | 0.466 · 0.593 | 0.550 · 0.774 |
| **small ResNet + ECA, mean pool** | 0.488 ± 0.022 | 0.726 ± 0.008 | 0.546 · 0.832 | 0.574 · 0.749 | 0.500 · 0.874 | 0.488 · 0.609 | 0.538 · 0.776 |
