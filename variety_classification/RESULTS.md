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

| # | model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| 1 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.906 [0.896, 0.916] | 0.978 [0.975, 0.981] |
| 2 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.920 [0.908, 0.931] | 0.979 [0.975, 0.982] |
| 3 | [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.897 [0.886, 0.908] | 0.970 [0.966, 0.973] |
| 4 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.909 [0.897, 0.921] | 0.973 [0.968, 0.977] |
| 5 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.915 [0.905, 0.924] | 0.970 [0.966, 0.973] |
| 6 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.908 [0.896, 0.920] | 0.972 [0.968, 0.977] |
| 7 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.921 [0.911, 0.931] | 0.976 [0.971, 0.980] |
| 8 | [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.895 [0.883, 0.906] | 0.964 [0.959, 0.969] |
| 9 | [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| 10 | [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] |
| 11 | [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] |
| 12 | [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.919 [0.910, 0.929] | 0.967 [0.961, 0.972] |

### RGB

| # | model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |

*Not shown yet: 12 more methods, waiting for their settings to finish (13 of 216 settings done). Methods with no finished setting are not counted.*

## Set 2: the grid, tuned per fold

| model | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| CNN, mean pool | 204 bands | F1 3; F2 8; F3 10; F4 14; F5 9 | 0.908 [0.898, 0.918] | 0.969 [0.963, 0.974] |
| CNN, attention pool | 204 bands | F1 7; F2 8; F3 3; F4 11; F5 4 | 0.891 [0.879, 0.903] | 0.965 [0.959, 0.971] |
| small ResNet, mean pool | 204 bands | F1 6; F2 8; F3 3; F4 9; F5 4 | 0.907 [0.896, 0.918] | 0.966 [0.961, 0.971] |
| small ResNet, attention pool | 204 bands | F1 5; F2 6; F3 3; F4 2; F5 6 | 0.907 [0.896, 0.918] | 0.974 [0.970, 0.979] |
| CNN + ECA, mean pool | 204 bands | F1 5; F2 10; F3 16; F4 13; F5 15 | 0.899 [0.888, 0.909] | 0.968 [0.963, 0.973] |
| CNN + ECA, attention pool | 204 bands | F1 5; F2 16; F3 2; F4 4; F5 11 | 0.905 [0.894, 0.916] | 0.969 [0.964, 0.973] |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 9; F3 5; F4 7; F5 5 | 0.908 [0.898, 0.917] | 0.978 [0.975, 0.981] |
| CNN + CBAM, attention pool | 204 bands | F1 1; F2 9; F3 5; F4 2; F5 11 | 0.928 [0.919, 0.936] | 0.980 [0.976, 0.983] |
| small ResNet + ECA, mean pool | 204 bands | F1 8; F2 13; F3 14; F4 1; F5 8 | 0.907 [0.895, 0.919] | 0.972 [0.967, 0.977] |
| small ResNet + ECA, attention pool | 204 bands | F1 5; F2 14; F3 2; F4 10; F5 7 | 0.923 [0.913, 0.933] | 0.970 [0.965, 0.973] |
| small ResNet + CBAM, mean pool | 204 bands | F1 11; F2 4; F3 5; F4 3; F5 7 | 0.912 [0.901, 0.924] | 0.976 [0.973, 0.980] |
| small ResNet + CBAM, attention pool | 204 bands | F1 11; F2 2; F3 5; F4 10; F5 6 | 0.910 [0.899, 0.920] | 0.975 [0.972, 0.979] |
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

| model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.920 [0.908, 0.931] | 0.979 [0.975, 0.982] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2347 | 0.915 [0.905, 0.925] | 0.977 [0.974, 0.981] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2409 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2419 | 0.928 [0.919, 0.937] | 0.975 [0.971, 0.978] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2452 | 0.920 [0.910, 0.930] | 0.976 [0.972, 0.979] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2493 | 0.903 [0.893, 0.912] | 0.972 [0.969, 0.975] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2521 | 0.910 [0.899, 0.921] | 0.973 [0.969, 0.976] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2589 | 0.912 [0.902, 0.921] | 0.972 [0.969, 0.976] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2707 | 0.916 [0.905, 0.926] | 0.970 [0.965, 0.975] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2830 | 0.914 [0.904, 0.924] | 0.973 [0.969, 0.977] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2842 | 0.898 [0.885, 0.910] | 0.958 [0.950, 0.964] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2894 | 0.904 [0.893, 0.915] | 0.971 [0.967, 0.975] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3026 | 0.902 [0.890, 0.913] | 0.966 [0.961, 0.971] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3099 | 0.905 [0.893, 0.916] | 0.971 [0.967, 0.975] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3170 | 0.899 [0.887, 0.910] | 0.957 [0.950, 0.963] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3234 | 0.926 [0.916, 0.935] | 0.973 [0.967, 0.977] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3317 | 0.912 [0.901, 0.923] | 0.966 [0.961, 0.971] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3662 | 0.895 [0.882, 0.906] | 0.949 [0.943, 0.956] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.906 [0.896, 0.916] | 0.978 [0.975, 0.981] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2360 | 0.916 [0.907, 0.925] | 0.978 [0.975, 0.981] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2400 | 0.914 [0.905, 0.924] | 0.977 [0.974, 0.980] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2479 | 0.913 [0.902, 0.923] | 0.972 [0.968, 0.976] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2483 | 0.907 [0.897, 0.916] | 0.977 [0.974, 0.979] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2488 | 0.915 [0.906, 0.924] | 0.974 [0.971, 0.977] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2570 | 0.924 [0.915, 0.933] | 0.975 [0.972, 0.978] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2572 | 0.916 [0.906, 0.926] | 0.974 [0.970, 0.978] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2612 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2662 | 0.914 [0.905, 0.924] | 0.973 [0.969, 0.976] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2779 | 0.932 [0.923, 0.941] | 0.978 [0.974, 0.982] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2831 | 0.916 [0.906, 0.926] | 0.977 [0.974, 0.981] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2945 | 0.912 [0.901, 0.923] | 0.975 [0.970, 0.979] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2948 | 0.911 [0.900, 0.921] | 0.969 [0.964, 0.973] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3042 | 0.936 [0.928, 0.943] | 0.970 [0.966, 0.974] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3132 | 0.909 [0.899, 0.919] | 0.966 [0.962, 0.970] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3215 | 0.913 [0.903, 0.923] | 0.970 [0.965, 0.975] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3266 | 0.897 [0.885, 0.909] | 0.958 [0.952, 0.964] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.897 [0.886, 0.908] | 0.970 [0.966, 0.973] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2524 | 0.895 [0.884, 0.906] | 0.972 [0.969, 0.975] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2701 | 0.902 [0.892, 0.913] | 0.967 [0.963, 0.971] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2836 | 0.915 [0.904, 0.925] | 0.973 [0.969, 0.977] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2872 | 0.904 [0.894, 0.914] | 0.971 [0.967, 0.974] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2917 | 0.887 [0.873, 0.899] | 0.968 [0.963, 0.972] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2981 | 0.930 [0.921, 0.938] | 0.963 [0.956, 0.969] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2989 | 0.895 [0.883, 0.906] | 0.964 [0.958, 0.970] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3102 | 0.908 [0.897, 0.918] | 0.962 [0.957, 0.967] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3130 | 0.918 [0.908, 0.927] | 0.965 [0.960, 0.969] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3138 | 0.903 [0.892, 0.914] | 0.962 [0.957, 0.967] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3391 | 0.897 [0.885, 0.909] | 0.966 [0.960, 0.972] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3623 | 0.897 [0.885, 0.908] | 0.954 [0.946, 0.960] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3638 | 0.892 [0.878, 0.904] | 0.948 [0.942, 0.954] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3701 | 0.893 [0.880, 0.906] | 0.944 [0.934, 0.954] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3789 | 0.899 [0.888, 0.909] | 0.966 [0.959, 0.972] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3888 | 0.910 [0.899, 0.921] | 0.961 [0.953, 0.966] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.919 [0.910, 0.929] | 0.967 [0.961, 0.972] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3099 | 0.904 [0.894, 0.914] | 0.966 [0.962, 0.969] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3185 | 0.915 [0.905, 0.924] | 0.961 [0.956, 0.966] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3270 | 0.907 [0.897, 0.916] | 0.974 [0.969, 0.978] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3298 | 0.922 [0.912, 0.932] | 0.959 [0.954, 0.963] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3313 | 0.904 [0.894, 0.913] | 0.959 [0.954, 0.964] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3385 | 0.892 [0.880, 0.903] | 0.956 [0.950, 0.962] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3400 | 0.900 [0.889, 0.911] | 0.963 [0.958, 0.968] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3457 | 0.900 [0.889, 0.910] | 0.962 [0.956, 0.967] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3465 | 0.915 [0.904, 0.924] | 0.962 [0.956, 0.967] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3554 | 0.913 [0.903, 0.923] | 0.964 [0.956, 0.969] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3576 | 0.912 [0.901, 0.923] | 0.950 [0.943, 0.957] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3702 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3801 | 0.914 [0.904, 0.923] | 0.964 [0.959, 0.968] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3818 | 0.894 [0.882, 0.906] | 0.942 [0.934, 0.949] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3904 | 0.894 [0.883, 0.905] | 0.962 [0.956, 0.967] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3907 | 0.916 [0.905, 0.926] | 0.939 [0.930, 0.947] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3954 | 0.885 [0.874, 0.896] | 0.954 [0.948, 0.959] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.895 [0.883, 0.906] | 0.964 [0.959, 0.969] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2820 | 0.884 [0.870, 0.897] | 0.967 [0.961, 0.973] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2893 | 0.883 [0.871, 0.894] | 0.959 [0.953, 0.964] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2978 | 0.894 [0.882, 0.905] | 0.963 [0.958, 0.968] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2999 | 0.905 [0.894, 0.915] | 0.971 [0.966, 0.976] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3113 | 0.896 [0.884, 0.907] | 0.962 [0.957, 0.966] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3193 | 0.905 [0.893, 0.916] | 0.963 [0.956, 0.968] |
| [CNN, attention pool](../variety_classification/cnn/results/all_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3227 | 0.885 [0.873, 0.897] | 0.965 [0.960, 0.970] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3424 | 0.898 [0.886, 0.909] | 0.960 [0.955, 0.965] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3458 | 0.900 [0.888, 0.911] | 0.951 [0.943, 0.958] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3651 | 0.896 [0.884, 0.908] | 0.957 [0.949, 0.965] |
| [CNN, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3696 | 0.885 [0.871, 0.898] | 0.959 [0.952, 0.966] |
| [CNN, attention pool](../variety_classification/cnn/results/all_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3716 | 0.875 [0.862, 0.887] | 0.955 [0.948, 0.962] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3850 | 0.891 [0.878, 0.903] | 0.940 [0.928, 0.951] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3907 | 0.872 [0.857, 0.886] | 0.949 [0.939, 0.958] |
| [CNN, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4006 | 0.878 [0.865, 0.891] | 0.951 [0.942, 0.958] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4158 | 0.884 [0.870, 0.897] | 0.939 [0.929, 0.948] |
| [CNN, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4313 | 0.889 [0.876, 0.901] | 0.933 [0.924, 0.942] |
| [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3076 | 0.912 [0.902, 0.922] | 0.972 [0.968, 0.977] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3200 | 0.906 [0.896, 0.916] | 0.970 [0.965, 0.974] |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3254 | 0.910 [0.899, 0.921] | 0.968 [0.962, 0.973] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.900 [0.889, 0.911] | 0.960 [0.954, 0.966] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3413 | 0.902 [0.891, 0.913] | 0.958 [0.952, 0.964] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3435 | 0.913 [0.902, 0.923] | 0.948 [0.940, 0.955] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3454 | 0.899 [0.888, 0.910] | 0.965 [0.960, 0.969] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3587 | 0.901 [0.891, 0.910] | 0.951 [0.945, 0.958] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3690 | 0.894 [0.882, 0.906] | 0.955 [0.948, 0.961] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3691 | 0.903 [0.890, 0.914] | 0.952 [0.945, 0.960] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3802 | 0.913 [0.903, 0.922] | 0.953 [0.948, 0.958] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3804 | 0.906 [0.897, 0.916] | 0.959 [0.953, 0.965] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3814 | 0.906 [0.895, 0.916] | 0.962 [0.957, 0.967] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3943 | 0.892 [0.879, 0.904] | 0.942 [0.933, 0.950] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4037 | 0.896 [0.886, 0.906] | 0.940 [0.931, 0.949] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4066 | 0.921 [0.911, 0.931] | 0.954 [0.947, 0.960] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4434 | 0.890 [0.879, 0.901] | 0.918 [0.906, 0.931] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.915 [0.905, 0.924] | 0.970 [0.966, 0.973] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2563 | 0.914 [0.903, 0.924] | 0.975 [0.972, 0.979] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2619 | 0.904 [0.892, 0.915] | 0.973 [0.969, 0.976] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2678 | 0.897 [0.886, 0.908] | 0.971 [0.967, 0.975] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2797 | 0.901 [0.889, 0.912] | 0.970 [0.967, 0.973] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2821 | 0.908 [0.897, 0.918] | 0.970 [0.967, 0.974] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2887 | 0.904 [0.893, 0.914] | 0.972 [0.968, 0.975] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3034 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3088 | 0.913 [0.903, 0.923] | 0.970 [0.966, 0.973] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3160 | 0.909 [0.900, 0.918] | 0.969 [0.964, 0.973] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3198 | 0.903 [0.892, 0.915] | 0.959 [0.954, 0.964] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3229 | 0.911 [0.900, 0.922] | 0.963 [0.958, 0.967] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3249 | 0.909 [0.899, 0.919] | 0.969 [0.964, 0.973] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3264 | 0.916 [0.907, 0.925] | 0.966 [0.961, 0.970] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3280 | 0.923 [0.913, 0.932] | 0.967 [0.963, 0.971] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3295 | 0.913 [0.902, 0.923] | 0.965 [0.959, 0.971] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3363 | 0.911 [0.900, 0.921] | 0.962 [0.957, 0.967] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3588 | 0.890 [0.878, 0.901] | 0.960 [0.955, 0.965] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.908 [0.896, 0.920] | 0.972 [0.968, 0.977] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2679 | 0.903 [0.893, 0.913] | 0.966 [0.962, 0.969] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2794 | 0.909 [0.900, 0.919] | 0.965 [0.961, 0.970] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2966 | 0.910 [0.900, 0.919] | 0.962 [0.957, 0.966] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3043 | 0.901 [0.888, 0.913] | 0.965 [0.961, 0.970] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3084 | 0.903 [0.895, 0.912] | 0.972 [0.968, 0.975] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3177 | 0.899 [0.889, 0.909] | 0.968 [0.963, 0.972] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3211 | 0.895 [0.882, 0.906] | 0.951 [0.945, 0.958] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3270 | 0.919 [0.910, 0.928] | 0.965 [0.958, 0.971] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3298 | 0.902 [0.891, 0.912] | 0.961 [0.957, 0.965] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3304 | 0.905 [0.895, 0.915] | 0.972 [0.968, 0.976] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3351 | 0.902 [0.891, 0.913] | 0.962 [0.956, 0.968] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3388 | 0.910 [0.900, 0.921] | 0.968 [0.963, 0.973] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3564 | 0.912 [0.902, 0.922] | 0.971 [0.967, 0.976] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3569 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3611 | 0.918 [0.905, 0.929] | 0.927 [0.914, 0.940] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3623 | 0.901 [0.890, 0.912] | 0.964 [0.960, 0.968] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4021 | 0.898 [0.888, 0.908] | 0.957 [0.951, 0.964] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.921 [0.911, 0.931] | 0.976 [0.971, 0.980] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2712 | 0.920 [0.910, 0.930] | 0.965 [0.960, 0.969] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2723 | 0.918 [0.907, 0.929] | 0.970 [0.964, 0.976] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2763 | 0.920 [0.911, 0.929] | 0.972 [0.967, 0.976] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2764 | 0.932 [0.924, 0.940] | 0.966 [0.961, 0.970] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2815 | 0.915 [0.906, 0.924] | 0.967 [0.962, 0.972] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2821 | 0.914 [0.906, 0.922] | 0.968 [0.964, 0.973] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3038 | 0.917 [0.907, 0.927] | 0.966 [0.961, 0.971] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3053 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3079 | 0.900 [0.887, 0.912] | 0.968 [0.963, 0.973] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3129 | 0.908 [0.896, 0.919] | 0.972 [0.968, 0.977] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3157 | 0.903 [0.891, 0.915] | 0.967 [0.961, 0.972] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3265 | 0.896 [0.885, 0.907] | 0.959 [0.955, 0.964] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3319 | 0.915 [0.905, 0.925] | 0.976 [0.972, 0.980] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3483 | 0.891 [0.880, 0.902] | 0.957 [0.950, 0.963] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3581 | 0.894 [0.881, 0.906] | 0.967 [0.961, 0.973] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3628 | 0.884 [0.870, 0.898] | 0.947 [0.940, 0.955] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3843 | 0.901 [0.891, 0.911] | 0.963 [0.957, 0.968] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.909 [0.897, 0.921] | 0.973 [0.968, 0.977] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2671 | 0.902 [0.890, 0.914] | 0.959 [0.952, 0.966] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2859 | 0.909 [0.899, 0.919] | 0.969 [0.965, 0.974] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2859 | 0.903 [0.891, 0.915] | 0.966 [0.960, 0.972] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2992 | 0.910 [0.900, 0.920] | 0.959 [0.951, 0.967] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3035 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3046 | 0.908 [0.899, 0.917] | 0.956 [0.950, 0.962] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3095 | 0.905 [0.893, 0.917] | 0.944 [0.935, 0.953] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3130 | 0.917 [0.906, 0.927] | 0.978 [0.974, 0.981] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3141 | 0.912 [0.901, 0.922] | 0.973 [0.969, 0.977] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3164 | 0.902 [0.892, 0.912] | 0.956 [0.950, 0.961] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3176 | 0.899 [0.888, 0.910] | 0.959 [0.954, 0.965] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3236 | 0.899 [0.889, 0.909] | 0.954 [0.948, 0.959] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3329 | 0.901 [0.889, 0.912] | 0.955 [0.945, 0.964] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3482 | 0.903 [0.891, 0.915] | 0.968 [0.963, 0.973] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3497 | 0.907 [0.896, 0.917] | 0.963 [0.958, 0.969] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3514 | 0.909 [0.900, 0.918] | 0.969 [0.965, 0.973] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3777 | 0.913 [0.903, 0.923] | 0.960 [0.955, 0.965] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2817 | 0.911 [0.901, 0.921] | 0.972 [0.966, 0.977] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2974 | 0.913 [0.902, 0.924] | 0.976 [0.972, 0.980] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3064 | 0.895 [0.882, 0.907] | 0.967 [0.962, 0.972] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3102 | 0.907 [0.895, 0.919] | 0.974 [0.969, 0.978] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3253 | 0.892 [0.880, 0.904] | 0.961 [0.955, 0.967] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3317 | 0.920 [0.908, 0.932] | 0.971 [0.966, 0.977] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3339 | 0.910 [0.898, 0.922] | 0.973 [0.968, 0.978] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3390 | 0.902 [0.891, 0.913] | 0.964 [0.959, 0.968] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3444 | 0.902 [0.888, 0.915] | 0.973 [0.969, 0.978] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3469 | 0.893 [0.881, 0.905] | 0.952 [0.944, 0.959] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_lr0.003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3649 | 0.901 [0.889, 0.913] | 0.957 [0.950, 0.963] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3688 | 0.908 [0.897, 0.919] | 0.950 [0.941, 0.958] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3707 | 0.895 [0.885, 0.905] | 0.963 [0.957, 0.970] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3775 | 0.885 [0.871, 0.898] | 0.934 [0.923, 0.945] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3792 | 0.899 [0.888, 0.910] | 0.964 [0.958, 0.969] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3805 | 0.878 [0.865, 0.890] | 0.961 [0.955, 0.965] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4342 | 0.903 [0.893, 0.913] | 0.960 [0.954, 0.965] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3125 | 0.906 [0.895, 0.916] | 0.971 [0.966, 0.976] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3233 | 0.911 [0.899, 0.923] | 0.966 [0.959, 0.971] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3235 | 0.898 [0.887, 0.909] | 0.952 [0.945, 0.959] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3285 | 0.910 [0.898, 0.923] | 0.971 [0.963, 0.977] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3335 | 0.898 [0.886, 0.910] | 0.947 [0.939, 0.954] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3342 | 0.911 [0.900, 0.921] | 0.960 [0.955, 0.965] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3387 | 0.903 [0.891, 0.915] | 0.975 [0.969, 0.980] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3478 | 0.902 [0.891, 0.913] | 0.939 [0.931, 0.947] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3490 | 0.909 [0.898, 0.919] | 0.957 [0.950, 0.963] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3490 | 0.899 [0.888, 0.910] | 0.961 [0.955, 0.966] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3564 | 0.905 [0.894, 0.915] | 0.958 [0.953, 0.963] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3621 | 0.910 [0.898, 0.922] | 0.964 [0.956, 0.971] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3682 | 0.894 [0.882, 0.905] | 0.965 [0.959, 0.970] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3819 | 0.898 [0.885, 0.910] | 0.961 [0.954, 0.968] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4109 | 0.908 [0.896, 0.919] | 0.957 [0.948, 0.965] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4165 | 0.891 [0.879, 0.903] | 0.960 [0.953, 0.966] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4336 | 0.900 [0.886, 0.913] | 0.958 [0.951, 0.965] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2047 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1898 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2570 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2158 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] |
| [CNN, attention pool](../variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2908 | 0.903 [0.886, 0.919] | 0.966 [0.958, 0.974] |
| [CNN, mean pool](../variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2213 | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] |
| [CNN, mean pool](../variety_classification/cnn/results/rgb_dropout0.25_lr0.0003_wd0.0001/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2219 | 0.912 [0.898, 0.926] | 0.971 [0.964, 0.978] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2097 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2063 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2526 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2008 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] |
| [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2527 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] |
| [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2297 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] |
