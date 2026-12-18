# Disease CNN: CNN, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb`.

**What finished.**

- Leafroll, CNN, attention pool: 5 seeds × 5 folds
- Leafroll, CNN, mean pool: 5 seeds × 5 folds
- Red blotch, CNN, attention pool: 5 seeds × 5 folds
- Red blotch, CNN, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 | 0.100 | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN, attention pool** | 0.447 ± 0.038 | 0.103 ± 0.026 | 0.486 · 0.271 | 0.461 · 0.154 | 0.500 · 0.138 | 0.489 · 0.183 | 0.475 · 0.052 |
| **CNN, mean pool** | 0.426 ± 0.041 | 0.088 ± 0.005 | 0.483 · 0.207 | 0.493 · 0.153 | 0.494 · 0.105 | 0.493 · 0.206 | 0.544 · 0.065 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. (mean ± SD) | AUPRC (mean ± SD) | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 | 0.793 | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN, attention pool** | 0.519 ± 0.019 | 0.728 ± 0.005 | 0.588 · 0.840 | 0.614 · 0.791 | 0.500 · 0.843 | 0.518 · 0.608 | 0.558 · 0.766 |
| **CNN, mean pool** | 0.495 ± 0.014 | 0.729 ± 0.014 | 0.575 · 0.849 | 0.578 · 0.772 | 0.500 · 0.900 | 0.486 · 0.606 | 0.545 · 0.768 |
