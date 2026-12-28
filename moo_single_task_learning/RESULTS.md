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
| six-head CNN | SGD | 204 bands | S5, S11, S17 | 6 | 15 models; 15 with 5 seeds on every fold |
| six-head small ResNet | SGD | 204 bands | S23, S29 | 6 | 8 models; 8 with 5 seeds on every fold |
| six-head CNN | AdamW | RGB | 6, 11 | 6 | 12 models; 12 with 5 seeds on every fold |
| six-head small ResNet | SGD | RGB | S5, S11, S17, S23, S29 | 6 | 27 models; 27 with 5 seeds on every fold |

## Summary

| task | chance | variety-only rule | logistic regression (204 bands) | set 1, top (204 bands) | set 1, top (RGB) | set 2, BA median (range) |
|---|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | 0.250 · 0.250 |  | 0.885 · 0.963 | six-head CNN, AdamW, LS: 0.888 · 0.958 | six-head small ResNet, SGD, UPGrad: 0.888 · 0.954 | 0.868 (0.827–0.889), 12 of 64 ready |
| Leafroll, pooled, all 998 leaves | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | six-head CNN, AdamW, LS: 0.756 · 0.443 | six-head small ResNet, SGD, UPGrad: 0.709 · 0.392 | 0.730 (0.688–0.756), 12 of 64 ready |
| Red blotch, pooled, all 998 leaves | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | six-head CNN, AdamW, LS: 0.687 · 0.850 | six-head small ResNet, SGD, UPGrad: 0.688 · 0.850 | 0.680 (0.671–0.691), 12 of 64 ready |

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
| 1 | [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.888 ± 0.024 | 0.954 ± 0.012 |
| 2 | [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.859 ± 0.009 | 0.936 ± 0.007 |
| 3 | [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.827 ± 0.020 | 0.918 ± 0.015 |

*Not shown yet: 21 more methods, waiting for their settings to finish (47 of 93 settings done). Methods with no finished setting are not counted.*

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
| 1 | [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.709 ± 0.012 | 0.392 ± 0.017 |
| 2 | [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.708 ± 0.016 | 0.386 ± 0.019 |
| 3 | [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.691 ± 0.020 | 0.410 ± 0.047 |

*Not shown yet: 21 more methods, waiting for their settings to finish (47 of 93 settings done). Methods with no finished setting are not counted.*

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
| 1 | [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.688 ± 0.012 | 0.850 ± 0.006 |
| 2 | [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.689 ± 0.011 | 0.851 ± 0.002 |
| 3 | [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.681 ± 0.008 | 0.844 ± 0.005 |

*Not shown yet: 21 more methods, waiting for their settings to finish (47 of 93 settings done). Methods with no finished setting are not counted.*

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
| six-head CNN, SGD, LS | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.889 ± 0.009 | 0.939 ± 0.002 |
| six-head CNN, AdamW, MGDA | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (2 of 3 settings) |  |  |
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
| six-head small ResNet, SGD, LS | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.827 ± 0.018 | 0.920 ± 0.015 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.864 ± 0.014 | 0.932 ± 0.012 |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.886 ± 0.013 | 0.947 ± 0.011 |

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
| six-head CNN, SGD, LS | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.729 ± 0.009 | 0.380 ± 0.010 |
| six-head CNN, AdamW, MGDA | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (2 of 3 settings) |  |  |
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
| six-head small ResNet, SGD, LS | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.688 ± 0.016 | 0.418 ± 0.050 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.704 ± 0.015 | 0.386 ± 0.013 |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.713 ± 0.010 | 0.387 ± 0.019 |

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
| six-head CNN, SGD, LS | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (3 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (1 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (2 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (2 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.688 ± 0.010 | 0.854 ± 0.005 |
| six-head CNN, AdamW, MGDA | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (2 of 3 settings) |  |  |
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
| six-head small ResNet, SGD, LS | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (4 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.675 ± 0.014 | 0.843 ± 0.005 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.691 ± 0.012 | 0.850 ± 0.004 |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.688 ± 0.008 | 0.847 ± 0.009 |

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
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2366 (six-head only) | 0.870 ± 0.020 | 0.911 ± 0.022 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.882 ± 0.014 | 0.937 ± 0.016 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.872 ± 0.016 | 0.926 ± 0.010 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6193 (six-head only) | 0.862 ± 0.022 | 0.912 ± 0.034 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.882 ± 0.009 | 0.946 ± 0.010 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4401 (six-head only) | 0.873 ± 0.017 | 0.917 ± 0.026 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3372 (six-head only) | 0.876 ± 0.008 | 0.925 ± 0.022 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.876 ± 0.009 | 0.944 ± 0.007 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3723 (six-head only) | 0.871 ± 0.010 | 0.932 ± 0.025 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.869 ± 0.021 | 0.945 ± 0.011 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2841 (six-head only) | 0.874 ± 0.024 | 0.934 ± 0.012 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.895 ± 0.011 | 0.966 ± 0.009 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 1.9604 (six-head only) | 0.890 ± 0.013 | 0.956 ± 0.007 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 4.5817 (six-head only) | 0.523 ± 0.054 | 0.601 ± 0.072 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3531 (six-head only) | 0.795 ± 0.047 | 0.845 ± 0.030 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6766 (six-head only) | 0.793 ± 0.037 | 0.837 ± 0.040 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6706 (six-head only) | 0.847 ± 0.026 | 0.897 ± 0.029 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0942 (six-head only) | 0.803 ± 0.039 | 0.842 ± 0.037 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1467 (six-head only) | 0.812 ± 0.041 | 0.872 ± 0.032 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2813 (six-head only) | 0.882 ± 0.016 | 0.924 ± 0.017 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.7058 (six-head only) | 0.824 ± 0.027 | 0.884 ± 0.017 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2476 (six-head only) | 0.880 ± 0.011 | 0.939 ± 0.007 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2660 (six-head only) | 0.872 ± 0.012 | 0.933 ± 0.006 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9792 (six-head only) | 0.832 ± 0.011 | 0.912 ± 0.010 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.1766 (six-head only) | 0.811 ± 0.020 | 0.892 ± 0.021 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.8432 (six-head only) | 0.831 ± 0.007 | 0.911 ± 0.009 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0288 (six-head only) | 0.807 ± 0.027 | 0.882 ± 0.018 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5780 (six-head only) | 0.851 ± 0.009 | 0.920 ± 0.007 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5869 (six-head only) | 0.848 ± 0.012 | 0.926 ± 0.011 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7600 (six-head only) | 0.840 ± 0.009 | 0.919 ± 0.004 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9274 (six-head only) | 0.828 ± 0.015 | 0.906 ± 0.009 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3744 (six-head only) | 0.867 ± 0.020 | 0.929 ± 0.013 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2962 (six-head only) | 0.877 ± 0.015 | 0.940 ± 0.016 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1168 (six-head only) | 0.860 ± 0.013 | 0.931 ± 0.017 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4869 (six-head only) | 0.830 ± 0.027 | 0.915 ± 0.014 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9197 (six-head only) | 0.797 ± 0.022 | 0.878 ± 0.025 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 259412.4677 (six-head only) | 0.372 ± 0.047 | 0.424 ± 0.061 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4853 (six-head only) | 0.839 ± 0.018 | 0.922 ± 0.020 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3497 (six-head only) | 0.812 ± 0.016 | 0.900 ± 0.010 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6228 (six-head only) | 0.768 ± 0.007 | 0.860 ± 0.010 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.9125 (six-head only) | 0.726 ± 0.025 | 0.811 ± 0.022 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6547 (six-head only) | 0.852 ± 0.013 | 0.934 ± 0.006 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8386 (six-head only) | 0.834 ± 0.013 | 0.918 ± 0.010 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1074 (six-head only) | 0.791 ± 0.034 | 0.871 ± 0.030 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5493 (six-head only) | 0.729 ± 0.008 | 0.810 ± 0.018 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5318 (six-head only) | 0.854 ± 0.005 | 0.932 ± 0.005 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.859 ± 0.009 | 0.936 ± 0.007 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5697 (six-head only) | 0.837 ± 0.018 | 0.914 ± 0.015 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8809 (six-head only) | 0.794 ± 0.017 | 0.877 ± 0.016 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4228 (six-head only) | 0.753 ± 0.027 | 0.825 ± 0.028 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.827 ± 0.020 | 0.918 ± 0.015 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0149 (six-head only) | 0.822 ± 0.022 | 0.915 ± 0.014 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0232 (six-head only) | 0.832 ± 0.020 | 0.916 ± 0.010 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1361 (six-head only) | 0.806 ± 0.033 | 0.889 ± 0.017 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5613 (six-head only) | 0.739 ± 0.010 | 0.811 ± 0.024 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2031 (six-head only) | 0.878 ± 0.024 | 0.947 ± 0.006 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.888 ± 0.024 | 0.954 ± 0.012 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2535 (six-head only) | 0.863 ± 0.021 | 0.931 ± 0.012 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5657 (six-head only) | 0.833 ± 0.020 | 0.906 ± 0.019 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4068 (six-head only) | 0.737 ± 0.029 | 0.796 ± 0.044 |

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
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2366 (six-head only) | 0.746 ± 0.008 | 0.453 ± 0.027 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.713 ± 0.019 | 0.401 ± 0.027 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.711 ± 0.024 | 0.430 ± 0.016 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6193 (six-head only) | 0.659 ± 0.015 | 0.418 ± 0.027 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.745 ± 0.011 | 0.398 ± 0.016 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4401 (six-head only) | 0.748 ± 0.006 | 0.396 ± 0.024 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3372 (six-head only) | 0.718 ± 0.010 | 0.423 ± 0.033 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.749 ± 0.006 | 0.401 ± 0.015 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3723 (six-head only) | 0.738 ± 0.012 | 0.406 ± 0.005 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.731 ± 0.015 | 0.423 ± 0.024 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2841 (six-head only) | 0.707 ± 0.036 | 0.419 ± 0.026 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.746 ± 0.010 | 0.430 ± 0.027 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 1.9604 (six-head only) | 0.738 ± 0.017 | 0.425 ± 0.028 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 4.5817 (six-head only) | 0.580 ± 0.036 | 0.318 ± 0.026 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3531 (six-head only) | 0.637 ± 0.062 | 0.409 ± 0.044 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6766 (six-head only) | 0.687 ± 0.028 | 0.461 ± 0.034 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6706 (six-head only) | 0.690 ± 0.043 | 0.423 ± 0.028 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0942 (six-head only) | 0.675 ± 0.024 | 0.424 ± 0.039 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1467 (six-head only) | 0.656 ± 0.040 | 0.422 ± 0.041 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2813 (six-head only) | 0.692 ± 0.025 | 0.453 ± 0.042 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.7058 (six-head only) | 0.706 ± 0.032 | 0.467 ± 0.024 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2476 (six-head only) | 0.727 ± 0.008 | 0.379 ± 0.013 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2660 (six-head only) | 0.729 ± 0.006 | 0.392 ± 0.007 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9792 (six-head only) | 0.669 ± 0.011 | 0.389 ± 0.017 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.1766 (six-head only) | 0.658 ± 0.025 | 0.393 ± 0.024 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.8432 (six-head only) | 0.705 ± 0.016 | 0.383 ± 0.010 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0288 (six-head only) | 0.681 ± 0.014 | 0.395 ± 0.015 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5780 (six-head only) | 0.708 ± 0.008 | 0.386 ± 0.012 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5869 (six-head only) | 0.705 ± 0.010 | 0.394 ± 0.022 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7600 (six-head only) | 0.701 ± 0.013 | 0.379 ± 0.005 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9274 (six-head only) | 0.676 ± 0.007 | 0.391 ± 0.021 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3744 (six-head only) | 0.722 ± 0.012 | 0.400 ± 0.020 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2962 (six-head only) | 0.730 ± 0.016 | 0.403 ± 0.018 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1168 (six-head only) | 0.711 ± 0.005 | 0.410 ± 0.016 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4869 (six-head only) | 0.713 ± 0.008 | 0.410 ± 0.030 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9197 (six-head only) | 0.680 ± 0.023 | 0.408 ± 0.042 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 259412.4677 (six-head only) | 0.568 ± 0.011 | 0.327 ± 0.021 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4853 (six-head only) | 0.630 ± 0.025 | 0.386 ± 0.016 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3497 (six-head only) | 0.633 ± 0.043 | 0.383 ± 0.038 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6228 (six-head only) | 0.636 ± 0.036 | 0.424 ± 0.039 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.9125 (six-head only) | 0.644 ± 0.025 | 0.398 ± 0.023 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6547 (six-head only) | 0.696 ± 0.022 | 0.383 ± 0.015 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8386 (six-head only) | 0.701 ± 0.018 | 0.387 ± 0.016 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1074 (six-head only) | 0.686 ± 0.033 | 0.434 ± 0.056 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5493 (six-head only) | 0.663 ± 0.022 | 0.415 ± 0.045 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5318 (six-head only) | 0.688 ± 0.018 | 0.369 ± 0.014 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.708 ± 0.016 | 0.386 ± 0.019 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5697 (six-head only) | 0.692 ± 0.026 | 0.409 ± 0.024 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8809 (six-head only) | 0.659 ± 0.019 | 0.408 ± 0.020 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4228 (six-head only) | 0.664 ± 0.026 | 0.389 ± 0.040 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.691 ± 0.020 | 0.410 ± 0.047 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0149 (six-head only) | 0.708 ± 0.019 | 0.412 ± 0.019 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0232 (six-head only) | 0.683 ± 0.022 | 0.381 ± 0.020 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1361 (six-head only) | 0.680 ± 0.014 | 0.398 ± 0.023 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5613 (six-head only) | 0.643 ± 0.033 | 0.420 ± 0.022 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2031 (six-head only) | 0.714 ± 0.012 | 0.382 ± 0.020 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.709 ± 0.012 | 0.392 ± 0.017 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2535 (six-head only) | 0.713 ± 0.010 | 0.404 ± 0.014 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5657 (six-head only) | 0.698 ± 0.016 | 0.425 ± 0.020 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4068 (six-head only) | 0.643 ± 0.032 | 0.397 ± 0.041 |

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
| [six-head CNN, SGD, LS](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2366 (six-head only) | 0.691 ± 0.010 | 0.848 ± 0.004 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4855 (six-head only) | 0.699 ± 0.008 | 0.841 ± 0.004 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4794 (six-head only) | 0.691 ± 0.009 | 0.843 ± 0.004 |
| [six-head CNN, SGD, MGDA](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6193 (six-head only) | 0.677 ± 0.014 | 0.836 ± 0.013 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5201 (six-head only) | 0.697 ± 0.008 | 0.838 ± 0.002 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4401 (six-head only) | 0.698 ± 0.006 | 0.842 ± 0.009 |
| [six-head CNN, SGD, MGDA-GN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3372 (six-head only) | 0.698 ± 0.010 | 0.844 ± 0.010 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4145 (six-head only) | 0.695 ± 0.004 | 0.839 ± 0.008 |
| [six-head CNN, SGD, MGDA-LGN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3723 (six-head only) | 0.694 ± 0.008 | 0.842 ± 0.004 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.3171 (six-head only) | 0.689 ± 0.010 | 0.843 ± 0.004 |
| [six-head CNN, SGD, MGDA-LN](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2841 (six-head only) | 0.682 ± 0.015 | 0.841 ± 0.012 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.0161 (six-head only) | 0.690 ± 0.011 | 0.849 ± 0.004 |
| [six-head CNN, SGD, UPGrad](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 1.9604 (six-head only) | 0.687 ± 0.013 | 0.846 ± 0.003 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 4.5817 (six-head only) | 0.570 ± 0.028 | 0.734 ± 0.030 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3531 (six-head only) | 0.619 ± 0.022 | 0.798 ± 0.021 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6766 (six-head only) | 0.665 ± 0.014 | 0.824 ± 0.010 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6706 (six-head only) | 0.655 ± 0.027 | 0.827 ± 0.013 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0942 (six-head only) | 0.654 ± 0.036 | 0.822 ± 0.009 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1467 (six-head only) | 0.656 ± 0.032 | 0.820 ± 0.018 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2813 (six-head only) | 0.687 ± 0.007 | 0.846 ± 0.006 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | 204 bands | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.7058 (six-head only) | 0.674 ± 0.023 | 0.831 ± 0.009 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2476 (six-head only) | 0.692 ± 0.012 | 0.853 ± 0.004 |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2660 (six-head only) | 0.691 ± 0.005 | 0.853 ± 0.002 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9792 (six-head only) | 0.683 ± 0.012 | 0.842 ± 0.006 |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.1766 (six-head only) | 0.679 ± 0.017 | 0.832 ± 0.011 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.8432 (six-head only) | 0.695 ± 0.007 | 0.846 ± 0.004 |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0288 (six-head only) | 0.678 ± 0.012 | 0.841 ± 0.010 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5780 (six-head only) | 0.697 ± 0.013 | 0.848 ± 0.005 |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5869 (six-head only) | 0.689 ± 0.005 | 0.846 ± 0.005 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7600 (six-head only) | 0.688 ± 0.006 | 0.842 ± 0.003 |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9274 (six-head only) | 0.684 ± 0.012 | 0.841 ± 0.010 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3744 (six-head only) | 0.693 ± 0.006 | 0.848 ± 0.006 |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_rgb_dropout0.25_wd0.1_all998/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2962 (six-head only) | 0.692 ± 0.004 | 0.852 ± 0.003 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1168 (six-head only) | 0.686 ± 0.009 | 0.849 ± 0.006 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4869 (six-head only) | 0.677 ± 0.014 | 0.845 ± 0.005 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9197 (six-head only) | 0.664 ± 0.012 | 0.834 ± 0.009 |
| [six-head small ResNet, SGD, LS](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 259412.4677 (six-head only) | 0.562 ± 0.035 | 0.719 ± 0.051 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4853 (six-head only) | 0.679 ± 0.010 | 0.842 ± 0.006 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.3497 (six-head only) | 0.670 ± 0.020 | 0.841 ± 0.010 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.6228 (six-head only) | 0.653 ± 0.004 | 0.833 ± 0.004 |
| [six-head small ResNet, SGD, MGDA](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.9125 (six-head only) | 0.615 ± 0.017 | 0.803 ± 0.021 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.6547 (six-head only) | 0.693 ± 0.007 | 0.852 ± 0.004 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8386 (six-head only) | 0.683 ± 0.008 | 0.844 ± 0.006 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1074 (six-head only) | 0.673 ± 0.020 | 0.839 ± 0.015 |
| [six-head small ResNet, SGD, MGDA-GN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5493 (six-head only) | 0.669 ± 0.013 | 0.834 ± 0.008 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5318 (six-head only) | 0.685 ± 0.009 | 0.850 ± 0.002 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.4616 (six-head only) | 0.689 ± 0.011 | 0.851 ± 0.002 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5697 (six-head only) | 0.684 ± 0.008 | 0.839 ± 0.009 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.8809 (six-head only) | 0.664 ± 0.015 | 0.835 ± 0.008 |
| [six-head small ResNet, SGD, MGDA-LGN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4228 (six-head only) | 0.640 ± 0.015 | 0.816 ± 0.013 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.9196 (six-head only) | 0.681 ± 0.008 | 0.844 ± 0.005 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0149 (six-head only) | 0.677 ± 0.017 | 0.844 ± 0.006 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.0232 (six-head only) | 0.680 ± 0.011 | 0.836 ± 0.003 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.1361 (six-head only) | 0.662 ± 0.016 | 0.836 ± 0.007 |
| [six-head small ResNet, SGD, MGDA-LN](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.5613 (six-head only) | 0.653 ± 0.018 | 0.824 ± 0.020 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.001_wd0.005_all998/final_report.md) | RGB | SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2031 (six-head only) | 0.697 ± 0.008 | 0.856 ± 0.004 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.003_wd0.005_all998/final_report.md) | RGB | SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.1692 (six-head only) | 0.688 ± 0.012 | 0.850 ± 0.006 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.01_wd0.005_all998/final_report.md) | RGB | SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.2535 (six-head only) | 0.688 ± 0.006 | 0.846 ± 0.007 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.03_wd0.005_all998/final_report.md) | RGB | SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 2.5657 (six-head only) | 0.679 ± 0.010 | 0.837 ± 0.006 |
| [six-head small ResNet, SGD, UPGrad](../moo_single_task_learning/results/small_resnet_sgd_rgb_dropout0.25_lr0.1_wd0.005_all998/final_report.md) | RGB | SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 | 5 seeds × 5 folds | 3.4068 (six-head only) | 0.659 ± 0.013 | 0.820 ± 0.014 |
