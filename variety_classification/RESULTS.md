# Variety: results

## What was tried

### Settings

AdamW:

| setting | learning rate | weight decay | dropout |  |
|---|---|---|---|---|
| 1 | 0.001 | 0.01 | 0.5 | plan |
| 2 | 0.0003 | 0.0001 | 0.25 |  |
| 3 | 0.0003 | 0.0001 | 0.5 |  |
| 4 | 0.0003 | 0.01 | 0.25 |  |
| 5 | 0.0003 | 0.01 | 0.5 |  |
| 6 | 0.0003 | 0.1 | 0.25 |  |
| 7 | 0.0003 | 0.1 | 0.5 |  |
| 8 | 0.001 | 0.0001 | 0.25 |  |
| 9 | 0.001 | 0.0001 | 0.5 |  |
| 10 | 0.001 | 0.01 | 0.25 |  |
| 11 | 0.001 | 0.1 | 0.25 |  |
| 12 | 0.001 | 0.1 | 0.5 |  |
| 13 | 0.003 | 0.0001 | 0.25 |  |
| 14 | 0.003 | 0.0001 | 0.5 |  |
| 15 | 0.003 | 0.01 | 0.25 |  |
| 16 | 0.003 | 0.01 | 0.5 |  |
| 17 | 0.003 | 0.1 | 0.25 |  |
| 18 | 0.003 | 0.1 | 0.5 |  |

- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA (channel attention) or with CBAM (channel + spatial attention); 6 backbones.
- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.
- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each pixel's r, g, b normalised).
- **Plan setting** (setting 1; every CNN, both band sets): AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5.
- **AdamW grid** (every CNN, both poolings, 204 bands and RGB; `tuning_grid/`): learning rate 0.0003 / 0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other than the plan's (settings 2–18).
- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 epochs, stopping early on the validation row's loss (patience 15); cross-entropy; 5 seeds (0–4).
- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.
- **Six-head models** also have variety heads; their loss is not comparable, so they are on [../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md), not here.

| CNN | bands | settings trained |
|---|---|---|
| CNN + CBAM, attention pool | 204 bands | 1–18 |
| CNN + CBAM, mean pool | 204 bands | 1–18 |
| CNN + ECA, attention pool | 204 bands | 1–18 |
| CNN + ECA, mean pool | 204 bands | 1–18 |
| CNN, attention pool | 204 bands | 1–18 |
| CNN, mean pool | 204 bands | 1–18 |
| small ResNet + CBAM, attention pool | 204 bands | 1–18 |
| small ResNet + CBAM, mean pool | 204 bands | 1–18 |
| small ResNet + ECA, attention pool | 204 bands | 1–18 |
| small ResNet + ECA, mean pool | 204 bands | 1–18 |
| small ResNet, attention pool | 204 bands | 1–18 |
| small ResNet, mean pool | 204 bands | 1–18 |
| CNN + CBAM, attention pool | RGB | 1 |
| CNN + CBAM, mean pool | RGB | 1 |
| CNN + ECA, attention pool | RGB | 1 |
| CNN + ECA, mean pool | RGB | 1 |
| CNN, attention pool | RGB | 1 |
| CNN, mean pool | RGB | 1–2 |
| small ResNet + CBAM, attention pool | RGB | 1 |
| small ResNet + CBAM, mean pool | RGB | 1 |
| small ResNet + ECA, attention pool | RGB | 1 |
| small ResNet + ECA, mean pool | RGB | 1 |
| small ResNet, attention pool | RGB | 1 |
| small ResNet, mean pool | RGB | 1 |

## Set 1: one setting per method, the same on every fold

### 204 bands

| # | model | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | 204 bands |  |  |  | 0.885 | 0.963 |
| 1 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.912 ± 0.016 | 0.969 ± 0.014 |
| 2 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.900 ± 0.019 | 0.967 ± 0.006 |
| 3 | [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.886 ± 0.016 | 0.957 ± 0.008 |
| 4 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.901 ± 0.020 | 0.952 ± 0.021 |
| 5 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.901 ± 0.019 | 0.964 ± 0.005 |
| 6 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.884 ± 0.012 | 0.952 ± 0.016 |
| 7 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.910 ± 0.012 | 0.961 ± 0.004 |
| 8 | [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.886 ± 0.009 | 0.950 ± 0.009 |
| 9 | [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.895 ± 0.012 | 0.960 ± 0.005 |
| 10 | [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.879 ± 0.015 | 0.949 ± 0.021 |
| 11 | [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.876 ± 0.012 | 0.932 ± 0.016 |
| 12 | [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.891 ± 0.019 | 0.948 ± 0.014 |

### RGB

| # | model | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | RGB |  |  |  | 0.675 | 0.693 |

*Not shown yet: 12 more methods, waiting for their settings to finish (13 of 216 settings done). Methods with no finished setting are not counted.*

## Set 2: the grid, tuned per fold

| model | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  | 0.885 | 0.963 |
| *logistic regression* | RGB |  | 0.675 | 0.693 |
| CNN, mean pool | 204 bands | F1 3; F2 8; F3 10; F4 14; F5 9 | 0.895 ± 0.009 | 0.959 ± 0.012 |
| CNN, attention pool | 204 bands | F1 7; F2 8; F3 3; F4 11; F5 4 | 0.881 ± 0.012 | 0.954 ± 0.008 |
| small ResNet, mean pool | 204 bands | F1 6; F2 8; F3 3; F4 9; F5 4 | 0.895 ± 0.018 | 0.945 ± 0.011 |
| small ResNet, attention pool | 204 bands | F1 5; F2 6; F3 3; F4 2; F5 6 | 0.895 ± 0.018 | 0.963 ± 0.008 |
| CNN + ECA, mean pool | 204 bands | F1 5; F2 10; F3 16; F4 13; F5 15 | 0.884 ± 0.015 | 0.960 ± 0.008 |
| CNN + ECA, attention pool | 204 bands | F1 5; F2 16; F3 2; F4 4; F5 11 | 0.882 ± 0.023 | 0.959 ± 0.007 |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 9; F3 5; F4 7; F5 5 | 0.913 ± 0.017 | 0.972 ± 0.008 |
| CNN + CBAM, attention pool | 204 bands | F1 1; F2 9; F3 5; F4 2; F5 11 | 0.903 ± 0.022 | 0.967 ± 0.007 |
| small ResNet + ECA, mean pool | 204 bands | F1 8; F2 13; F3 14; F4 1; F5 8 | 0.898 ± 0.023 | 0.949 ± 0.022 |
| small ResNet + ECA, attention pool | 204 bands | F1 5; F2 14; F3 2; F4 10; F5 7 | 0.910 ± 0.017 | 0.961 ± 0.007 |
| small ResNet + CBAM, mean pool | 204 bands | F1 11; F2 4; F3 5; F4 3; F5 7 | 0.895 ± 0.010 | 0.967 ± 0.011 |
| small ResNet + CBAM, attention pool | 204 bands | F1 11; F2 2; F3 5; F4 10; F5 6 | 0.899 ± 0.021 | 0.968 ± 0.011 |
| CNN, mean pool | RGB | pending (2 of 18 settings) |  |  |
| CNN, attention pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet, mean pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet, attention pool | RGB | pending (1 of 18 settings) |  |  |
| CNN + ECA, mean pool | RGB | pending (1 of 18 settings) |  |  |
| CNN + ECA, attention pool | RGB | pending (1 of 18 settings) |  |  |
| CNN + CBAM, mean pool | RGB | pending (1 of 18 settings) |  |  |
| CNN + CBAM, attention pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet + ECA, mean pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet + ECA, attention pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet + CBAM, mean pool | RGB | pending (1 of 18 settings) |  |  |
| small ResNet + CBAM, attention pool | RGB | pending (1 of 18 settings) |  |  |

## All results

| model | bands | setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 | 0.963 |
| *logistic regression* | RGB |  |  |  | 0.675 | 0.693 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.900 ± 0.019 | 0.967 ± 0.006 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2347 | 0.895 ± 0.020 | 0.963 ± 0.004 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2409 | 0.881 ± 0.028 | 0.956 ± 0.003 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2419 | 0.900 ± 0.034 | 0.964 ± 0.009 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2452 | 0.887 ± 0.031 | 0.963 ± 0.011 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2493 | 0.886 ± 0.024 | 0.965 ± 0.011 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2521 | 0.889 ± 0.025 | 0.958 ± 0.016 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2589 | 0.904 ± 0.011 | 0.965 ± 0.002 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2707 | 0.893 ± 0.012 | 0.955 ± 0.009 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2830 | 0.903 ± 0.013 | 0.959 ± 0.015 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2842 | 0.870 ± 0.038 | 0.933 ± 0.033 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2894 | 0.884 ± 0.012 | 0.950 ± 0.011 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3026 | 0.876 ± 0.023 | 0.942 ± 0.026 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3099 | 0.884 ± 0.021 | 0.959 ± 0.018 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3170 | 0.880 ± 0.018 | 0.938 ± 0.015 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3234 | 0.885 ± 0.023 | 0.943 ± 0.019 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3317 | 0.866 ± 0.040 | 0.930 ± 0.026 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3662 | 0.852 ± 0.035 | 0.917 ± 0.032 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.912 ± 0.016 | 0.969 ± 0.014 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2360 | 0.903 ± 0.011 | 0.970 ± 0.009 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2400 | 0.911 ± 0.015 | 0.969 ± 0.009 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2479 | 0.901 ± 0.017 | 0.958 ± 0.014 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2483 | 0.897 ± 0.022 | 0.965 ± 0.003 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2488 | 0.906 ± 0.021 | 0.964 ± 0.011 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2570 | 0.911 ± 0.018 | 0.963 ± 0.006 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2572 | 0.900 ± 0.009 | 0.955 ± 0.015 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2612 | 0.891 ± 0.032 | 0.958 ± 0.017 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2662 | 0.883 ± 0.013 | 0.961 ± 0.007 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2779 | 0.903 ± 0.017 | 0.966 ± 0.010 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2831 | 0.896 ± 0.016 | 0.958 ± 0.017 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2945 | 0.894 ± 0.015 | 0.956 ± 0.009 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2948 | 0.884 ± 0.020 | 0.939 ± 0.014 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3042 | 0.889 ± 0.026 | 0.939 ± 0.017 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3132 | 0.874 ± 0.021 | 0.948 ± 0.006 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3215 | 0.883 ± 0.008 | 0.940 ± 0.013 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3266 | 0.862 ± 0.037 | 0.937 ± 0.018 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.886 ± 0.016 | 0.957 ± 0.008 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2524 | 0.877 ± 0.018 | 0.961 ± 0.008 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2701 | 0.873 ± 0.025 | 0.952 ± 0.009 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2836 | 0.872 ± 0.024 | 0.961 ± 0.007 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2872 | 0.894 ± 0.021 | 0.960 ± 0.013 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2917 | 0.869 ± 0.028 | 0.951 ± 0.010 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2981 | 0.895 ± 0.019 | 0.940 ± 0.024 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2989 | 0.877 ± 0.022 | 0.946 ± 0.011 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3102 | 0.871 ± 0.013 | 0.943 ± 0.009 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3130 | 0.889 ± 0.015 | 0.949 ± 0.021 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3138 | 0.878 ± 0.011 | 0.940 ± 0.019 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.869 ± 0.022 | 0.945 ± 0.019 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3391 | 0.876 ± 0.006 | 0.944 ± 0.007 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3623 | 0.853 ± 0.021 | 0.927 ± 0.027 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3638 | 0.864 ± 0.010 | 0.911 ± 0.029 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3701 | 0.844 ± 0.024 | 0.905 ± 0.013 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3789 | 0.877 ± 0.021 | 0.940 ± 0.009 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3888 | 0.867 ± 0.011 | 0.925 ± 0.031 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.891 ± 0.019 | 0.948 ± 0.014 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3099 | 0.880 ± 0.035 | 0.951 ± 0.022 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3185 | 0.869 ± 0.029 | 0.944 ± 0.009 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3270 | 0.887 ± 0.021 | 0.949 ± 0.009 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3298 | 0.872 ± 0.012 | 0.936 ± 0.025 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3313 | 0.870 ± 0.018 | 0.941 ± 0.011 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3385 | 0.873 ± 0.016 | 0.940 ± 0.018 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3400 | 0.859 ± 0.025 | 0.944 ± 0.014 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3457 | 0.870 ± 0.012 | 0.949 ± 0.006 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3465 | 0.863 ± 0.015 | 0.928 ± 0.015 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3554 | 0.883 ± 0.012 | 0.929 ± 0.022 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3576 | 0.874 ± 0.032 | 0.932 ± 0.005 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3702 | 0.857 ± 0.029 | 0.932 ± 0.016 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3801 | 0.887 ± 0.017 | 0.943 ± 0.022 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3818 | 0.868 ± 0.019 | 0.918 ± 0.019 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3904 | 0.863 ± 0.016 | 0.935 ± 0.019 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3907 | 0.868 ± 0.021 | 0.913 ± 0.036 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3954 | 0.858 ± 0.032 | 0.928 ± 0.039 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.886 ± 0.009 | 0.950 ± 0.009 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2820 | 0.882 ± 0.014 | 0.947 ± 0.010 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2893 | 0.866 ± 0.024 | 0.946 ± 0.012 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2978 | 0.872 ± 0.010 | 0.949 ± 0.008 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2999 | 0.890 ± 0.007 | 0.956 ± 0.003 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3113 | 0.875 ± 0.022 | 0.949 ± 0.008 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3193 | 0.874 ± 0.022 | 0.945 ± 0.017 |
| [CNN, attention pool](../variety_classification/cnn/results/all_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3227 | 0.869 ± 0.019 | 0.931 ± 0.017 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3424 | 0.870 ± 0.005 | 0.927 ± 0.029 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3458 | 0.875 ± 0.024 | 0.923 ± 0.020 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3651 | 0.856 ± 0.034 | 0.922 ± 0.014 |
| [CNN, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3696 | 0.854 ± 0.022 | 0.940 ± 0.017 |
| [CNN, attention pool](../variety_classification/cnn/results/all_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3716 | 0.850 ± 0.032 | 0.922 ± 0.010 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3850 | 0.872 ± 0.019 | 0.899 ± 0.026 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3907 | 0.834 ± 0.020 | 0.909 ± 0.033 |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4006 | 0.838 ± 0.042 | 0.901 ± 0.032 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4158 | 0.840 ± 0.042 | 0.877 ± 0.041 |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4313 | 0.848 ± 0.015 | 0.895 ± 0.021 |
| [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.879 ± 0.015 | 0.949 ± 0.021 |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3076 | 0.894 ± 0.014 | 0.943 ± 0.014 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3200 | 0.878 ± 0.006 | 0.953 ± 0.012 |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3254 | 0.863 ± 0.021 | 0.942 ± 0.013 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.874 ± 0.024 | 0.941 ± 0.004 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3413 | 0.870 ± 0.009 | 0.937 ± 0.028 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3435 | 0.872 ± 0.040 | 0.929 ± 0.015 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3454 | 0.861 ± 0.016 | 0.944 ± 0.010 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3587 | 0.862 ± 0.022 | 0.939 ± 0.002 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3690 | 0.867 ± 0.016 | 0.924 ± 0.024 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3691 | 0.879 ± 0.016 | 0.927 ± 0.018 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3802 | 0.870 ± 0.026 | 0.935 ± 0.031 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3804 | 0.875 ± 0.010 | 0.928 ± 0.017 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3814 | 0.872 ± 0.025 | 0.938 ± 0.019 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3943 | 0.857 ± 0.025 | 0.922 ± 0.029 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4037 | 0.856 ± 0.016 | 0.917 ± 0.028 |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4066 | 0.868 ± 0.019 | 0.922 ± 0.010 |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4434 | 0.850 ± 0.029 | 0.896 ± 0.026 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.901 ± 0.019 | 0.964 ± 0.005 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2563 | 0.899 ± 0.015 | 0.965 ± 0.012 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2619 | 0.897 ± 0.011 | 0.964 ± 0.006 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2678 | 0.885 ± 0.025 | 0.958 ± 0.008 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2797 | 0.888 ± 0.014 | 0.959 ± 0.012 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2821 | 0.890 ± 0.015 | 0.959 ± 0.013 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2887 | 0.892 ± 0.029 | 0.959 ± 0.010 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3034 | 0.883 ± 0.029 | 0.951 ± 0.019 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3088 | 0.893 ± 0.017 | 0.960 ± 0.009 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3160 | 0.894 ± 0.022 | 0.958 ± 0.012 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3198 | 0.872 ± 0.022 | 0.941 ± 0.015 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3229 | 0.885 ± 0.022 | 0.951 ± 0.015 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3249 | 0.897 ± 0.015 | 0.958 ± 0.012 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3264 | 0.900 ± 0.012 | 0.955 ± 0.015 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3280 | 0.879 ± 0.025 | 0.955 ± 0.015 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3295 | 0.903 ± 0.009 | 0.943 ± 0.010 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3363 | 0.891 ± 0.019 | 0.950 ± 0.005 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3588 | 0.879 ± 0.015 | 0.936 ± 0.015 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.884 ± 0.012 | 0.952 ± 0.016 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2679 | 0.885 ± 0.029 | 0.949 ± 0.022 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2794 | 0.890 ± 0.023 | 0.954 ± 0.011 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2966 | 0.889 ± 0.017 | 0.935 ± 0.026 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3043 | 0.879 ± 0.013 | 0.948 ± 0.010 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3084 | 0.888 ± 0.014 | 0.960 ± 0.004 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3177 | 0.881 ± 0.022 | 0.952 ± 0.007 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3211 | 0.867 ± 0.026 | 0.934 ± 0.005 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3270 | 0.889 ± 0.017 | 0.945 ± 0.007 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3298 | 0.880 ± 0.027 | 0.936 ± 0.020 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3304 | 0.893 ± 0.015 | 0.947 ± 0.018 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3351 | 0.880 ± 0.015 | 0.946 ± 0.016 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3388 | 0.891 ± 0.017 | 0.943 ± 0.016 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3564 | 0.897 ± 0.022 | 0.945 ± 0.010 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3569 | 0.883 ± 0.021 | 0.943 ± 0.014 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3611 | 0.876 ± 0.015 | 0.918 ± 0.018 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3623 | 0.888 ± 0.010 | 0.942 ± 0.015 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4021 | 0.882 ± 0.021 | 0.933 ± 0.030 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.910 ± 0.012 | 0.961 ± 0.004 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2712 | 0.900 ± 0.019 | 0.956 ± 0.015 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2723 | 0.908 ± 0.010 | 0.962 ± 0.008 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2763 | 0.903 ± 0.009 | 0.962 ± 0.008 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2764 | 0.908 ± 0.013 | 0.959 ± 0.006 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2815 | 0.900 ± 0.009 | 0.962 ± 0.005 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2821 | 0.900 ± 0.008 | 0.963 ± 0.006 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3038 | 0.892 ± 0.016 | 0.947 ± 0.010 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3053 | 0.904 ± 0.012 | 0.958 ± 0.014 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3079 | 0.874 ± 0.008 | 0.943 ± 0.010 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3129 | 0.892 ± 0.025 | 0.953 ± 0.010 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3157 | 0.888 ± 0.025 | 0.944 ± 0.016 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3265 | 0.882 ± 0.021 | 0.952 ± 0.013 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3319 | 0.897 ± 0.013 | 0.959 ± 0.013 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3483 | 0.875 ± 0.021 | 0.937 ± 0.026 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3581 | 0.881 ± 0.020 | 0.924 ± 0.026 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3628 | 0.861 ± 0.022 | 0.919 ± 0.010 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3843 | 0.880 ± 0.019 | 0.943 ± 0.007 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.901 ± 0.020 | 0.952 ± 0.021 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2671 | 0.886 ± 0.019 | 0.948 ± 0.018 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2859 | 0.899 ± 0.019 | 0.954 ± 0.007 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2859 | 0.890 ± 0.017 | 0.948 ± 0.012 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2992 | 0.893 ± 0.017 | 0.937 ± 0.010 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3035 | 0.880 ± 0.010 | 0.943 ± 0.017 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3046 | 0.883 ± 0.016 | 0.937 ± 0.016 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3095 | 0.883 ± 0.012 | 0.925 ± 0.025 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3130 | 0.898 ± 0.010 | 0.953 ± 0.015 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3141 | 0.883 ± 0.028 | 0.949 ± 0.019 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3164 | 0.881 ± 0.011 | 0.940 ± 0.014 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3176 | 0.881 ± 0.016 | 0.941 ± 0.013 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3236 | 0.879 ± 0.015 | 0.942 ± 0.020 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3329 | 0.876 ± 0.013 | 0.932 ± 0.012 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3482 | 0.885 ± 0.023 | 0.944 ± 0.018 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3497 | 0.888 ± 0.020 | 0.942 ± 0.015 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3514 | 0.890 ± 0.017 | 0.953 ± 0.006 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3777 | 0.872 ± 0.024 | 0.934 ± 0.018 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.895 ± 0.012 | 0.960 ± 0.005 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2817 | 0.895 ± 0.017 | 0.957 ± 0.007 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2974 | 0.900 ± 0.009 | 0.964 ± 0.008 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3064 | 0.879 ± 0.020 | 0.944 ± 0.013 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3102 | 0.888 ± 0.017 | 0.951 ± 0.023 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3253 | 0.874 ± 0.015 | 0.934 ± 0.030 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3317 | 0.888 ± 0.012 | 0.948 ± 0.015 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3339 | 0.893 ± 0.018 | 0.951 ± 0.009 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3390 | 0.888 ± 0.004 | 0.946 ± 0.008 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3444 | 0.885 ± 0.018 | 0.943 ± 0.015 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3469 | 0.863 ± 0.018 | 0.933 ± 0.009 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3649 | 0.874 ± 0.012 | 0.926 ± 0.020 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3688 | 0.888 ± 0.015 | 0.930 ± 0.016 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3707 | 0.885 ± 0.010 | 0.944 ± 0.012 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3775 | 0.868 ± 0.021 | 0.917 ± 0.023 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3792 | 0.877 ± 0.018 | 0.937 ± 0.017 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3805 | 0.863 ± 0.026 | 0.922 ± 0.037 |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4342 | 0.877 ± 0.010 | 0.934 ± 0.018 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.876 ± 0.012 | 0.932 ± 0.016 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3125 | 0.889 ± 0.026 | 0.944 ± 0.015 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3233 | 0.894 ± 0.009 | 0.943 ± 0.016 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3235 | 0.883 ± 0.014 | 0.933 ± 0.017 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3285 | 0.891 ± 0.020 | 0.932 ± 0.021 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3335 | 0.878 ± 0.026 | 0.925 ± 0.022 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3342 | 0.881 ± 0.018 | 0.930 ± 0.012 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3387 | 0.878 ± 0.021 | 0.935 ± 0.016 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3478 | 0.883 ± 0.007 | 0.923 ± 0.020 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3490 | 0.883 ± 0.021 | 0.930 ± 0.017 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3490 | 0.883 ± 0.012 | 0.936 ± 0.012 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3564 | 0.881 ± 0.017 | 0.942 ± 0.005 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3621 | 0.885 ± 0.020 | 0.931 ± 0.021 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3682 | 0.874 ± 0.027 | 0.936 ± 0.023 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3819 | 0.870 ± 0.034 | 0.929 ± 0.020 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4109 | 0.864 ± 0.029 | 0.908 ± 0.034 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4165 | 0.856 ± 0.043 | 0.927 ± 0.033 |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4336 | 0.859 ± 0.050 | 0.910 ± 0.032 |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2047 | 0.905 ± 0.021 | 0.958 ± 0.014 |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1898 | 0.903 ± 0.010 | 0.962 ± 0.006 |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2570 | 0.877 ± 0.012 | 0.947 ± 0.005 |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2158 | 0.895 ± 0.012 | 0.958 ± 0.009 |
| [CNN, attention pool](../variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2908 | 0.874 ± 0.015 | 0.939 ± 0.005 |
| [CNN, mean pool](../variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2213 | 0.896 ± 0.015 | 0.959 ± 0.010 |
| [CNN, mean pool](../variety_classification/cnn/results/rgb_dropout0.25_lr0.0003_wd0.0001/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2219 | 0.899 ± 0.020 | 0.959 ± 0.011 |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2097 | 0.889 ± 0.010 | 0.953 ± 0.012 |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2063 | 0.882 ± 0.028 | 0.951 ± 0.019 |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2526 | 0.873 ± 0.016 | 0.942 ± 0.009 |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2008 | 0.904 ± 0.019 | 0.967 ± 0.012 |
| [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2527 | 0.880 ± 0.018 | 0.950 ± 0.016 |
| [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2297 | 0.890 ± 0.029 | 0.961 ± 0.016 |
