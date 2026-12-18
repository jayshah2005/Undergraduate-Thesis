# Disease CNN: CNN + ECA, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca`.

**What finished.**

- Leafroll, CNN + ECA, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + ECA, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + ECA, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN + ECA, attention pool** | 0.476 ± 0.045 | 0.096 ± 0.017 | 0.500 · 0.161 | 0.472 · 0.146 | 0.500 · 0.065 | 0.489 · 0.286 | 0.500 · 0.046 |
| **CNN + ECA, mean pool** | 0.473 ± 0.037 | 0.104 ± 0.013 | 0.492 · 0.197 | 0.466 · 0.145 | 0.500 · 0.083 | 0.509 · 0.170 | 0.508 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + ECA, attention pool** | 0.521 ± 0.042 | 0.742 ± 0.022 | 0.586 · 0.846 | 0.609 · 0.795 | 0.524 · 0.890 | 0.497 · 0.611 | 0.565 · 0.776 |
| **CNN + ECA, mean pool** | 0.506 ± 0.012 | 0.740 ± 0.013 | 0.586 · 0.838 | 0.589 · 0.784 | 0.507 · 0.884 | 0.476 · 0.608 | 0.572 · 0.772 |
