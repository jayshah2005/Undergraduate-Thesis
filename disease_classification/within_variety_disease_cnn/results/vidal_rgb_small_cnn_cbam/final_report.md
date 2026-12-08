# Disease CNN: CNN + CBAM, Vidal, RGB

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.5 (the plan's setting). Folder `disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam`.

**What finished.**

- Leafroll, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Leafroll, CNN + CBAM, mean pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, attention pool: 5 seeds × 5 folds
- Red blotch, CNN + CBAM, mean pool: 5 seeds × 5 folds

## Leafroll, Vidal (26 + / 224 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.104 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.411 [0.300, 0.529] | 0.424 · 0.156 | 0.477 · 0.156 | 0.223 · 0.059 | 0.435 · 0.164 | 0.688 · 0.056 |
| **CNN + CBAM, attention pool** | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] | 0.452 · 0.264 | 0.542 · 0.147 | 0.500 · 0.052 | 0.527 · 0.236 | 0.500 · 0.035 |
| **CNN + CBAM, mean pool** | 0.432 [0.399, 0.475] | 0.088 [0.076, 0.143] | 0.389 [0.314, 0.476] | 0.384 · 0.134 | 0.443 · 0.128 | 0.500 · 0.055 | 0.527 · 0.217 | 0.500 · 0.047 |

## Red blotch, Vidal (173 + / 77 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |  |  |  |  |  |
| *logistic regression (RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.607 [0.533, 0.674] | 0.515 · 0.865 | 0.585 · 0.800 | 0.583 · 0.929 | 0.493 · 0.673 | 0.478 · 0.791 |
| **CNN + CBAM, attention pool** | 0.533 [0.485, 0.584] | 0.762 [0.726, 0.800] | 0.561 [0.506, 0.615] | 0.603 · 0.866 | 0.648 · 0.817 | 0.500 · 0.948 | 0.508 · 0.607 | 0.570 · 0.787 |
| **CNN + CBAM, mean pool** | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] | 0.590 · 0.845 | 0.663 · 0.805 | 0.652 · 0.918 | 0.525 · 0.602 | 0.539 · 0.788 |
