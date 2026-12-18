# MOO (six-head models): results

## What was tried

### Settings

AdamW:

| setting | learning rate | weight decay | dropout |
|---|---|---|---|
| 6 | 0.0003 | 0.1 | 0.25 |
| 11 | 0.001 | 0.1 | 0.25 |
| 17 | 0.003 | 0.1 | 0.25 |

SGD (momentum 0.9):

| setting | learning rate | weight decay | dropout |
|---|---|---|---|
| S5 | 0.001 | 0.005 | 0.25 |
| S11 | 0.003 | 0.005 | 0.25 |
| S17 | 0.01 | 0.005 | 0.25 |
| S23 | 0.03 | 0.005 | 0.25 |
| S29 | 0.1 | 0.005 | 0.25 |

- **One network, six outputs:** four variety heads, red blotch and leafroll, on a shared backbone; every head trains and is scored on all 998 leaves (leafroll keeps Cab Franc, which has 1 leafroll leaf in 250).
- **Networks:** the small CNN and the small ResNet, attention pooling.
- **Methods (how the six gradients are combined):** LS (plain sum), MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, SVD-PGA, OSNMF-PGA, UPGrad.
- **Bands:** all 204 bands and RGB.
- **AdamW:** weight decay 0.1 and dropout 0.25 fixed; learning rate 0.0003 / 0.001 / 0.003 (settings 6, 11, 17).
- **SGD** (momentum 0.9): weight decay 0.005 and dropout 0.25 fixed; learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 (settings S5, S11, S17, S23, S29).
- **Why these are fixed:** across the full grid (AdamW settings 1–18, SGD S1–S30, seed 0), dropout 0.25 had the lowest validation loss most often with both optimisers, and weight decay 0.005 with SGD; AdamW's weight decay was a near-tie (0.1 had the smallest median excess loss). The other settings' runs stay on disk.
- **Seeds:** 5 per setting.
- **Checkpoint:** one for every task: the epoch with the lowest summed validation loss of all six heads, so each model is one network for all tasks. (Training also saves each task's own best epoch; not used here.)
- **The same for every model:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 epochs, early stopping with patience 15; class-weighted cross-entropy per head.

| network | optimiser | bands | settings trained | methods | models |
|---|---|---|---|---|---|
| six-head CNN | AdamW | 204 bands | 6, 11, 17 | 8 | 24 models; 24 with 5 seeds on every fold |
| six-head CNN | SGD | 204 bands | S5, S11 | 6 | 8 models; 8 with 5 seeds on every fold |

## Summary

| task | chance | variety-only rule | logistic regression (204 bands) | set 1, top (204 bands) | set 1, top (RGB) | set 2, BA median (range) |
|---|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | 0.250 · 0.250 |  | 0.885 · 0.963 | six-head CNN, AdamW, LS: 0.888 · 0.958 | – | 0.868 (0.830–0.888), 8 of 64 ready |
| Leafroll, pooled, all 998 leaves | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | six-head CNN, AdamW, LS: 0.756 · 0.443 | – | 0.734 (0.719–0.756), 8 of 64 ready |
| Red blotch, pooled, all 998 leaves | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | six-head CNN, AdamW, LS: 0.687 · 0.850 | – | 0.678 (0.671–0.687), 8 of 64 ready |

## Set 1: one setting per method, the same on every fold

### Variety (4 classes), all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | 204 bands |  |  |  | 0.885 | 0.963 |
|  | *logistic regression* | RGB |  |  |  | 0.675 | 0.693 |
| 1 | [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.888 ± 0.014 | 0.958 ± 0.009 |
| 2 | [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.895 ± 0.008 | 0.962 ± 0.010 |
| 3 | [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.869 ± 0.012 | 0.938 ± 0.018 |
| 4 | [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.871 ± 0.023 | 0.938 ± 0.007 |
| 5 | [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.832 ± 0.038 | 0.904 ± 0.033 |
| 6 | [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.871 ± 0.031 | 0.938 ± 0.026 |
| 7 | [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.861 ± 0.035 | 0.928 ± 0.026 |
| 8 | [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.838 ± 0.017 | 0.921 ± 0.019 |

*Not shown yet: 6 more methods, waiting for their settings to finish (8 of 30 settings done). Methods with no finished setting are not counted.*

### Leafroll, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.257 |
|  | *logistic regression* | 204 bands |  |  |  | 0.711 | 0.377 |
|  | *logistic regression* | RGB |  |  |  | 0.637 | 0.365 |
|  | *variety-only rule* |  |  |  |  | 0.766 | 0.416 |
| 1 | [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.756 ± 0.008 | 0.443 ± 0.031 |
| 2 | [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.747 ± 0.017 | 0.436 ± 0.027 |
| 3 | [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.733 ± 0.017 | 0.441 ± 0.033 |
| 4 | [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.733 ± 0.011 | 0.420 ± 0.027 |
| 5 | [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.729 ± 0.010 | 0.418 ± 0.038 |
| 6 | [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.748 ± 0.009 | 0.445 ± 0.045 |
| 7 | [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.731 ± 0.010 | 0.400 ± 0.015 |
| 8 | [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.719 ± 0.024 | 0.428 ± 0.038 |

*Not shown yet: 6 more methods, waiting for their settings to finish (8 of 30 settings done). Methods with no finished setting are not counted.*

### Red blotch, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.638 |
|  | *logistic regression* | 204 bands |  |  |  | 0.663 | 0.808 |
|  | *logistic regression* | RGB |  |  |  | 0.641 | 0.792 |
|  | *variety-only rule* |  |  |  |  | 0.706 | 0.853 |
| 1 | [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.687 ± 0.017 | 0.850 ± 0.004 |
| 2 | [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.688 ± 0.007 | 0.844 ± 0.004 |
| 3 | [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.675 ± 0.015 | 0.830 ± 0.011 |
| 4 | [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.681 ± 0.013 | 0.839 ± 0.011 |
| 5 | [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.680 ± 0.010 | 0.834 ± 0.005 |
| 6 | [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.671 ± 0.023 | 0.836 ± 0.007 |
| 7 | [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.677 ± 0.012 | 0.837 ± 0.009 |
| 8 | [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.672 ± 0.013 | 0.834 ± 0.007 |

*Not shown yet: 6 more methods, waiting for their settings to finish (8 of 30 settings done). Methods with no finished setting are not counted.*

## Set 2: each method tuned per fold

### Variety (4 classes), all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.888 ± 0.014 | 0.958 ± 0.009 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.869 ± 0.012 | 0.938 ± 0.018 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.861 ± 0.035 | 0.928 ± 0.026 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.830 ± 0.038 | 0.907 ± 0.031 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.867 ± 0.027 | 0.935 ± 0.013 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.838 ± 0.017 | 0.921 ± 0.019 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.871 ± 0.031 | 0.938 ± 0.026 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.885 ± 0.015 | 0.954 ± 0.018 |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

### Leafroll, pooled, all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.756 ± 0.008 | 0.443 ± 0.031 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.733 ± 0.017 | 0.441 ± 0.033 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.731 ± 0.010 | 0.400 ± 0.015 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.729 ± 0.014 | 0.415 ± 0.028 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.735 ± 0.009 | 0.426 ± 0.028 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.719 ± 0.024 | 0.428 ± 0.038 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.748 ± 0.009 | 0.445 ± 0.045 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.749 ± 0.015 | 0.445 ± 0.031 |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

### Red blotch, pooled, all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.687 ± 0.017 | 0.850 ± 0.004 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.675 ± 0.015 | 0.830 ± 0.011 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.677 ± 0.012 | 0.837 ± 0.009 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.680 ± 0.016 | 0.834 ± 0.002 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.681 ± 0.014 | 0.840 ± 0.009 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.672 ± 0.013 | 0.834 ± 0.007 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.671 ± 0.023 | 0.836 ± 0.007 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.687 ± 0.012 | 0.848 ± 0.007 |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

## All results

### Variety (4 classes), all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 | 0.963 |
| *logistic regression* | RGB |  |  |  | 0.675 | 0.693 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.888 ± 0.014 | 0.958 ± 0.009 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.862 ± 0.025 | 0.937 ± 0.021 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3237 (six-head only) | 0.852 ± 0.023 | 0.922 ± 0.016 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.869 ± 0.012 | 0.938 ± 0.018 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.850 ± 0.024 | 0.902 ± 0.037 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0574 (six-head only) | 0.827 ± 0.013 | 0.869 ± 0.037 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.861 ± 0.035 | 0.928 ± 0.026 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.772 ± 0.039 | 0.882 ± 0.016 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 5.2674 (six-head only) | 0.737 ± 0.076 | 0.848 ± 0.086 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.871 ± 0.023 | 0.938 ± 0.007 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.840 ± 0.029 | 0.908 ± 0.018 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.2667 (six-head only) | 0.823 ± 0.025 | 0.856 ± 0.052 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.832 ± 0.038 | 0.904 ± 0.033 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.827 ± 0.029 | 0.905 ± 0.039 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.2338 (six-head only) | 0.771 ± 0.045 | 0.883 ± 0.017 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.871 ± 0.031 | 0.938 ± 0.026 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.775 ± 0.050 | 0.884 ± 0.043 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.2251 (six-head only) | 0.759 ± 0.066 | 0.845 ± 0.056 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.838 ± 0.017 | 0.921 ± 0.019 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.714 ± 0.050 | 0.821 ± 0.032 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.0829 (six-head only) | 0.730 ± 0.041 | 0.819 ± 0.067 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.895 ± 0.008 | 0.962 ± 0.010 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1842 (six-head only) | 0.860 ± 0.020 | 0.942 ± 0.022 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.4227 (six-head only) | 0.870 ± 0.012 | 0.907 ± 0.016 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0932 (six-head only) | 0.899 ± 0.010 | 0.951 ± 0.016 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1331 (six-head only) | 0.889 ± 0.011 | 0.945 ± 0.011 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.882 ± 0.014 | 0.937 ± 0.016 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.872 ± 0.016 | 0.926 ± 0.010 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.882 ± 0.009 | 0.946 ± 0.010 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.876 ± 0.009 | 0.944 ± 0.007 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.869 ± 0.021 | 0.945 ± 0.011 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.895 ± 0.011 | 0.966 ± 0.009 |

### Leafroll, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 | 0.377 |
| *logistic regression* | RGB |  |  |  | 0.637 | 0.365 |
| *variety-only rule* |  |  |  |  | 0.766 | 0.416 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.756 ± 0.008 | 0.443 ± 0.031 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.735 ± 0.010 | 0.426 ± 0.027 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3237 (six-head only) | 0.743 ± 0.015 | 0.449 ± 0.040 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.733 ± 0.017 | 0.441 ± 0.033 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.711 ± 0.028 | 0.426 ± 0.035 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0574 (six-head only) | 0.675 ± 0.025 | 0.411 ± 0.022 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.731 ± 0.010 | 0.400 ± 0.015 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.698 ± 0.016 | 0.425 ± 0.020 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 5.2674 (six-head only) | 0.667 ± 0.033 | 0.408 ± 0.041 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.733 ± 0.011 | 0.420 ± 0.027 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.717 ± 0.033 | 0.413 ± 0.042 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.2667 (six-head only) | 0.708 ± 0.027 | 0.427 ± 0.050 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.729 ± 0.010 | 0.418 ± 0.038 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.720 ± 0.022 | 0.411 ± 0.024 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.2338 (six-head only) | 0.708 ± 0.015 | 0.445 ± 0.028 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.748 ± 0.009 | 0.445 ± 0.045 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.682 ± 0.038 | 0.391 ± 0.041 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.2251 (six-head only) | 0.678 ± 0.019 | 0.411 ± 0.042 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.719 ± 0.024 | 0.428 ± 0.038 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.668 ± 0.032 | 0.385 ± 0.053 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.0829 (six-head only) | 0.658 ± 0.049 | 0.413 ± 0.031 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.747 ± 0.017 | 0.436 ± 0.027 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1842 (six-head only) | 0.732 ± 0.018 | 0.431 ± 0.023 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.4227 (six-head only) | 0.746 ± 0.010 | 0.446 ± 0.036 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0932 (six-head only) | 0.755 ± 0.012 | 0.467 ± 0.034 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1331 (six-head only) | 0.750 ± 0.009 | 0.475 ± 0.046 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.713 ± 0.019 | 0.401 ± 0.027 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.711 ± 0.024 | 0.430 ± 0.016 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.745 ± 0.011 | 0.398 ± 0.016 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.749 ± 0.006 | 0.401 ± 0.015 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.731 ± 0.015 | 0.423 ± 0.024 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.746 ± 0.010 | 0.430 ± 0.027 |

### Red blotch, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 | 0.808 |
| *logistic regression* | RGB |  |  |  | 0.641 | 0.792 |
| *variety-only rule* |  |  |  |  | 0.706 | 0.853 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.687 ± 0.017 | 0.850 ± 0.004 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.695 ± 0.004 | 0.851 ± 0.004 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3237 (six-head only) | 0.698 ± 0.015 | 0.847 ± 0.009 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.675 ± 0.015 | 0.830 ± 0.011 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.676 ± 0.022 | 0.832 ± 0.014 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0574 (six-head only) | 0.667 ± 0.022 | 0.825 ± 0.015 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.677 ± 0.012 | 0.837 ± 0.009 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.648 ± 0.019 | 0.822 ± 0.009 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 5.2674 (six-head only) | 0.632 ± 0.010 | 0.793 ± 0.009 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.681 ± 0.013 | 0.839 ± 0.011 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.673 ± 0.023 | 0.832 ± 0.014 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.2667 (six-head only) | 0.661 ± 0.013 | 0.824 ± 0.014 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.680 ± 0.010 | 0.834 ± 0.005 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.672 ± 0.018 | 0.836 ± 0.008 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.2338 (six-head only) | 0.646 ± 0.010 | 0.822 ± 0.014 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.671 ± 0.023 | 0.836 ± 0.007 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.669 ± 0.028 | 0.836 ± 0.010 |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.2251 (six-head only) | 0.648 ± 0.025 | 0.819 ± 0.017 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.672 ± 0.013 | 0.834 ± 0.007 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.635 ± 0.033 | 0.815 ± 0.016 |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 6.0829 (six-head only) | 0.646 ± 0.022 | 0.808 ± 0.029 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.688 ± 0.007 | 0.844 ± 0.004 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1842 (six-head only) | 0.684 ± 0.020 | 0.845 ± 0.005 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.4227 (six-head only) | 0.690 ± 0.010 | 0.843 ± 0.007 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0932 (six-head only) | 0.692 ± 0.006 | 0.845 ± 0.006 |
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1331 (six-head only) | 0.693 ± 0.007 | 0.848 ± 0.005 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.699 ± 0.008 | 0.841 ± 0.004 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.691 ± 0.009 | 0.843 ± 0.004 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.697 ± 0.008 | 0.838 ± 0.002 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.695 ± 0.004 | 0.839 ± 0.008 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.689 ± 0.010 | 0.843 ± 0.004 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.690 ± 0.011 | 0.849 ± 0.004 |
