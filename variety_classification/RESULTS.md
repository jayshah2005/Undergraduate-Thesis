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
| CNN + CBAM, attention pool | 204 bands | 1 |
| CNN + CBAM, mean pool | 204 bands | 1 |
| CNN + ECA, attention pool | 204 bands | 1 |
| CNN + ECA, mean pool | 204 bands | 1 |
| CNN, attention pool | 204 bands | 1–18 |
| CNN, mean pool | 204 bands | 1–18 |
| small ResNet + CBAM, attention pool | 204 bands | 1 |
| small ResNet + CBAM, mean pool | 204 bands | 1 |
| small ResNet + ECA, attention pool | 204 bands | 1 |
| small ResNet + ECA, mean pool | 204 bands | 1 |
| small ResNet, attention pool | 204 bands | 1–2, 4 |
| small ResNet, mean pool | 204 bands | 1–18 |
| CNN + CBAM, attention pool | RGB | 1 |
| CNN + CBAM, mean pool | RGB | 1 |
| CNN + ECA, attention pool | RGB | 1 |
| CNN + ECA, mean pool | RGB | 1 |
| CNN, attention pool | RGB | 1 |
| CNN, mean pool | RGB | 1 |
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
| 1 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2409 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] |
| 2 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2612 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] |
| 3 | [CNN, attention pool](../variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.895 [0.883, 0.906] | 0.964 [0.959, 0.969] |
| 4 | [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| 5 | [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] |
| 6 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3034 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] |
| 7 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3035 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] |
| 8 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3053 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] |
| 9 | [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] |
| 10 | [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] |
| 11 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3569 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] |
| 12 | [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3702 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] |

### RGB

| # | model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| 1 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1898 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] |
| 2 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2008 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] |
| 3 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2047 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] |
| 4 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2063 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] |
| 5 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2097 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] |
| 6 | [CNN + ECA, mean pool](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2158 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] |
| 7 | [CNN, mean pool](../variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2213 | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] |
| 8 | [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2297 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] |
| 9 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2526 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] |
| 10 | [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2527 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] |
| 11 | [CNN + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2570 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] |
| 12 | [CNN, attention pool](../variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2908 | 0.903 [0.886, 0.919] | 0.966 [0.958, 0.974] |

## Set 2: the grid, tuned per fold

| model | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| CNN, mean pool | 204 bands | F1 3; F2 8; F3 10; F4 14; F5 9 | 0.908 [0.898, 0.918] | 0.969 [0.963, 0.974] |
| CNN, attention pool | 204 bands | F1 7; F2 8; F3 3; F4 11; F5 4 | 0.891 [0.879, 0.903] | 0.965 [0.959, 0.971] |
| small ResNet, mean pool | 204 bands | F1 6; F2 8; F3 3; F4 9; F5 4 | 0.907 [0.896, 0.918] | 0.966 [0.961, 0.971] |
| small ResNet, attention pool | 204 bands | pending (3 of 18 settings) |  |  |
| CNN + ECA, mean pool | 204 bands | pending (1 of 18 settings) |  |  |
| CNN + ECA, attention pool | 204 bands | pending (1 of 18 settings) |  |  |
| CNN + CBAM, mean pool | 204 bands | pending (1 of 18 settings) |  |  |
| CNN + CBAM, attention pool | 204 bands | pending (1 of 18 settings) |  |  |
| small ResNet + ECA, mean pool | 204 bands | pending (1 of 18 settings) |  |  |
| small ResNet + ECA, attention pool | 204 bands | pending (1 of 18 settings) |  |  |
| small ResNet + CBAM, mean pool | 204 bands | pending (1 of 18 settings) |  |  |
| small ResNet + CBAM, attention pool | 204 bands | pending (1 of 18 settings) |  |  |
| CNN, mean pool | RGB | pending (1 of 18 settings) |  |  |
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
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2409 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2612 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3702 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] |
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
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3034 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3569 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3053 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3035 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.2974 | 0.913 [0.902, 0.924] | 0.976 [0.972, 0.980] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3707 | 0.895 [0.885, 0.905] | 0.963 [0.957, 0.970] |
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
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2097 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2063 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2526 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2008 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] |
| [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2527 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] |
| [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2297 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] |
