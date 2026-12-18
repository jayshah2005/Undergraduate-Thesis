# Disease CNN: small ResNet + CBAM, Vidal, RGB

**Training.** AdamW lr 0.003, weight decay 0.1, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.1_small_resnet_cbam`.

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
| **small ResNet + CBAM, attention pool** | 0.445 ± 0.014 | 0.116 ± 0.056 | 0.505 · 0.266 | 0.453 · 0.149 | 0.462 · 0.074 | 0.477 · 0.204 | 0.500 · 0.045 |
| **small ResNet + CBAM, mean pool** | 0.463 ± 0.033 | 0.107 ± 0.023 | 0.498 · 0.178 | 0.432 · 0.133 | 0.500 · 0.067 | 0.498 · 0.177 | 0.492 · 0.050 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **small ResNet + CBAM, attention pool** | 0.503 ± 0.013 | 0.733 ± 0.011 | 0.582 · 0.839 | 0.565 · 0.800 | 0.515 · 0.855 | 0.501 · 0.614 | 0.552 · 0.773 |
| **small ResNet + CBAM, mean pool** | 0.520 ± 0.011 | 0.748 ± 0.004 | 0.574 · 0.850 | 0.618 · 0.796 | 0.515 · 0.901 | 0.509 · 0.622 | 0.571 · 0.772 |
