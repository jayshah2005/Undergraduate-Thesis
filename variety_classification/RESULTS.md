# Variety: results

Built by `report_runs.py` (repo root) from every finished variety CNN, with logistic regression for reference. The task: tell the four varieties (Baco, Cab Franc, Chardonnay, Vidal) apart, 998 leaves. Every score is on field rows the model never trained on: 5 folds, each training on three rows, stopping early on the next row (the validation row) and scored on the held-out row. **Balanced accuracy (BA)**: the mean share of each variety found (chance 0.25). **AUPRC** and **AUC**: one-vs-rest, averaged over the varieties. Brackets: 95% interval from 2000 resamples of leaves within each field row × variety. The five seeds' probabilities are averaged before scoring. **Mean val. loss**: seed 0's lowest validation loss, averaged over the 5 folds. All categories: [../RESULTS.md](../RESULTS.md) (set 1), [../RESULTS_TUNED.md](../RESULTS_TUNED.md) (set 2); what was trained, cell by cell: [CONFIGURATIONS.md](CONFIGURATIONS.md).

## What was tried

- **Networks:** the small CNN and the small ResNet (`helpers/backbones.py`), each plain, with ECA (channel attention) or with CBAM (channel + spatial attention); 6 backbones.
- **Pooling over the leaf:** mean pooling or attention pooling; 6 backbones × 2 = 12 CNNs.
- **Bands:** all 204 bands (each pixel SNV-normalised) or RGB (the bands nearest 640, 550 and 460 nm, each pixel's r, g, b normalised).
- **Plan setting** (every CNN, both band sets): AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5.
- **AdamW grid** (CNN and small ResNet with mean pooling, 204 bands; `tuning_grid/`): learning rate 0.0003 / 0.001 / 0.003 × weight decay 0.0001 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 settings other than the plan's.
- **The same for every CNN:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 epochs, stopping early on the validation row's loss (patience 15); cross-entropy; 5 seeds (0–4).
- **Logistic regression:** the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 with balanced class weights; C from 1e-5 to 1e3, chosen on each fold's validation row.
- **Six-head models** also have variety heads; their loss is not comparable, so they are on [../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md), not here.

| CNN | bands | settings trained |
|---|---|---|
| CNN + CBAM, attention pool | 204 bands | plan only (1) |
| CNN + CBAM, mean pool | 204 bands | plan only (1) |
| CNN + ECA, attention pool | 204 bands | plan only (1) |
| CNN + ECA, mean pool | 204 bands | plan only (1) |
| CNN, attention pool | 204 bands | plan only (1) |
| CNN, mean pool | 204 bands | plan + 17 AdamW grid settings (18) |
| small ResNet + CBAM, attention pool | 204 bands | plan only (1) |
| small ResNet + CBAM, mean pool | 204 bands | plan only (1) |
| small ResNet + ECA, attention pool | 204 bands | plan only (1) |
| small ResNet + ECA, mean pool | 204 bands | plan only (1) |
| small ResNet, attention pool | 204 bands | plan only (1) |
| small ResNet, mean pool | 204 bands | plan + 17 AdamW grid settings (18) |
| CNN + CBAM, attention pool | RGB | plan only (1) |
| CNN + CBAM, mean pool | RGB | plan only (1) |
| CNN + ECA, attention pool | RGB | plan only (1) |
| CNN + ECA, mean pool | RGB | plan only (1) |
| CNN, attention pool | RGB | plan only (1) |
| CNN, mean pool | RGB | plan only (1) |
| small ResNet + CBAM, attention pool | RGB | plan only (1) |
| small ResNet + CBAM, mean pool | RGB | plan only (1) |
| small ResNet + ECA, attention pool | RGB | plan only (1) |
| small ResNet + ECA, mean pool | RGB | plan only (1) |
| small ResNet, attention pool | RGB | plan only (1) |
| small ResNet, mean pool | RGB | plan only (1) |

## Set 1: one setting per method, the same on every fold

Each method (network, pooling, bands) keeps one learning rate, weight decay and dropout on all 5 folds: of the settings it was trained with, the one with the lowest mean validation loss. Methods trained at the plan's setting only keep it. Ranked by mean validation loss, so the first row is the top method by validation loss.

### 204 bands

| # | model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 | 0.500 |
|  | *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] |
| 1 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1906 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] | 0.984 [0.982, 0.987] |
| 2 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2370 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] | 0.988 [0.986, 0.990] |
| 3 | [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2809 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] | 0.989 [0.987, 0.991] |
| 4 | [small ResNet, attention pool](../variety_classification/cnn/results/all_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2917 | 0.895 [0.885, 0.905] | 0.963 [0.957, 0.970] | 0.984 [0.981, 0.987] |
| 5 | [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2923 | 0.910 [0.898, 0.923] | 0.971 [0.963, 0.977] | 0.989 [0.986, 0.992] |
| 6 | [CNN, mean pool](../variety_classification/cnn/results/all_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2986 | 0.912 [0.902, 0.922] | 0.972 [0.968, 0.977] | 0.989 [0.987, 0.991] |
| 7 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3066 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] | 0.990 [0.989, 0.992] |
| 8 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3239 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] | 0.988 [0.985, 0.990] |
| 9 | [CNN, attention pool](../variety_classification/cnn/results/all_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3387 | 0.885 [0.873, 0.897] | 0.965 [0.960, 0.970] | 0.986 [0.983, 0.988] |
| 10 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3538 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] | 0.989 [0.987, 0.991] |
| 11 | [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4095 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] | 0.982 [0.980, 0.985] |
| 12 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4111 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] | 0.979 [0.975, 0.982] |

### RGB

| # | model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 | 0.500 |
|  | *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.864 [0.848, 0.880] |
| 1 | [CNN + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [CNN + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 3 | [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2045 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] | 0.988 [0.984, 0.991] |
| 4 | [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2088 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| 5 | [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2089 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] | 0.990 [0.986, 0.993] |
| 6 | [CNN + ECA, mean pool](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2237 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] | 0.988 [0.985, 0.991] |
| 7 | [CNN + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2610 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] | 0.989 [0.986, 0.992] |
| 8 | [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2627 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] | 0.989 [0.986, 0.992] |
| 9 | [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2629 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] | 0.988 [0.984, 0.991] |
| 10 | [CNN, mean pool](../variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2691 | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] | 0.988 [0.985, 0.991] |
| 11 | [CNN, attention pool](../variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2801 | 0.903 [0.886, 0.919] | 0.966 [0.958, 0.974] | 0.986 [0.983, 0.990] |
| 12 | [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2812 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] | 0.985 [0.981, 0.989] |

## Set 2: the grid, tuned per fold

Only the methods trained at every grid setting (CNN and small ResNet, mean pooling, 204 bands). Each fold takes the setting (learning rate / weight decay / dropout) with the lowest validation loss, the mean over the 5 seeds, on its own validation row, so folds can differ; the same numbers as [../RESULTS_TUNED.md](../RESULTS_TUNED.md).

| model | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 | 0.500 |
| *logistic regression* | 204 bands |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] |
| CNN, mean pool | 204 bands | F1 0.0003 / 0.0001 / 0.5; F2 0.001 / 0.0001 / 0.25; F3 0.001 / 0.01 / 0.25; F4 0.003 / 0.0001 / 0.5; F5 0.001 / 0.0001 / 0.5 | 0.908 [0.898, 0.918] | 0.969 [0.963, 0.974] | 0.987 [0.985, 0.989] |
| small ResNet, mean pool | 204 bands | F1 0.0003 / 0.1 / 0.25; F2 0.001 / 0.0001 / 0.25; F3 0.0003 / 0.0001 / 0.5; F4 0.001 / 0.0001 / 0.5; F5 0.0003 / 0.01 / 0.25 | 0.907 [0.896, 0.918] | 0.966 [0.961, 0.971] | 0.984 [0.981, 0.987] |

## All results

Every finished variety CNN at every setting (58 models): 204 bands first, then RGB; within each, by model, then by mean validation loss.

| model | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 | 0.500 |
| *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] |
| *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.864 [0.848, 0.880] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2370 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] | 0.988 [0.986, 0.990] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3538 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] | 0.989 [0.987, 0.991] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2809 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] | 0.989 [0.987, 0.991] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4095 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] | 0.982 [0.980, 0.985] |
| [CNN, attention pool](../variety_classification/cnn/results/all_attention/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3387 | 0.885 [0.873, 0.897] | 0.965 [0.960, 0.970] | 0.986 [0.983, 0.988] |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.2986 | 0.912 [0.902, 0.922] | 0.972 [0.968, 0.977] | 0.989 [0.987, 0.991] |
| [CNN, mean pool](../variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2990 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] | 0.987 [0.985, 0.989] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3046 | 0.906 [0.896, 0.916] | 0.970 [0.965, 0.974] | 0.987 [0.985, 0.989] |
| [CNN, mean pool](../variety_classification/cnn/results/all_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3185 | 0.910 [0.899, 0.921] | 0.968 [0.962, 0.973] | 0.985 [0.983, 0.988] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3336 | 0.900 [0.889, 0.911] | 0.960 [0.954, 0.966] | 0.983 [0.980, 0.985] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3345 | 0.899 [0.888, 0.910] | 0.965 [0.960, 0.969] | 0.984 [0.982, 0.986] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3406 | 0.902 [0.891, 0.913] | 0.958 [0.952, 0.964] | 0.980 [0.977, 0.983] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3424 | 0.906 [0.895, 0.916] | 0.962 [0.957, 0.967] | 0.982 [0.980, 0.984] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3830 | 0.890 [0.879, 0.901] | 0.918 [0.906, 0.931] | 0.963 [0.958, 0.968] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3950 | 0.901 [0.891, 0.910] | 0.951 [0.945, 0.958] | 0.977 [0.974, 0.981] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3967 | 0.906 [0.897, 0.916] | 0.959 [0.953, 0.965] | 0.982 [0.979, 0.984] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4065 | 0.913 [0.902, 0.923] | 0.948 [0.940, 0.955] | 0.975 [0.971, 0.979] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4136 | 0.896 [0.886, 0.906] | 0.940 [0.931, 0.949] | 0.971 [0.967, 0.975] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4164 | 0.903 [0.890, 0.914] | 0.952 [0.945, 0.960] | 0.977 [0.973, 0.981] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4239 | 0.892 [0.879, 0.904] | 0.942 [0.933, 0.950] | 0.973 [0.969, 0.977] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4332 | 0.894 [0.882, 0.906] | 0.955 [0.948, 0.961] | 0.979 [0.975, 0.982] |
| [CNN, mean pool](../variety_classification/cnn/results/all_dropout0.25/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4866 | 0.913 [0.903, 0.922] | 0.953 [0.948, 0.958] | 0.973 [0.970, 0.976] |
| [CNN, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4958 | 0.921 [0.911, 0.931] | 0.954 [0.947, 0.960] | 0.976 [0.973, 0.979] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1906 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] | 0.984 [0.982, 0.987] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4111 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] | 0.979 [0.975, 0.982] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3066 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] | 0.990 [0.989, 0.992] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3239 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] | 0.988 [0.985, 0.990] |
| [small ResNet, attention pool](../variety_classification/cnn/results/all_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2917 | 0.895 [0.885, 0.905] | 0.963 [0.957, 0.970] | 0.984 [0.981, 0.987] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2923 | 0.910 [0.898, 0.923] | 0.971 [0.963, 0.977] | 0.989 [0.986, 0.992] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3483 | 0.906 [0.895, 0.916] | 0.971 [0.966, 0.976] | 0.987 [0.985, 0.989] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3627 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] | 0.981 [0.977, 0.984] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3641 | 0.903 [0.891, 0.915] | 0.975 [0.969, 0.980] | 0.990 [0.988, 0.992] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3655 | 0.911 [0.899, 0.923] | 0.966 [0.959, 0.971] | 0.984 [0.981, 0.987] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3742 | 0.910 [0.898, 0.922] | 0.964 [0.956, 0.971] | 0.986 [0.983, 0.989] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3771 | 0.898 [0.887, 0.909] | 0.952 [0.945, 0.959] | 0.978 [0.974, 0.981] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3792 | 0.909 [0.898, 0.919] | 0.957 [0.950, 0.963] | 0.981 [0.977, 0.984] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3843 | 0.908 [0.896, 0.919] | 0.957 [0.948, 0.965] | 0.981 [0.978, 0.984] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3884 | 0.894 [0.882, 0.905] | 0.965 [0.959, 0.970] | 0.985 [0.982, 0.987] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3981 | 0.905 [0.894, 0.915] | 0.958 [0.953, 0.963] | 0.979 [0.977, 0.982] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3988 | 0.898 [0.885, 0.910] | 0.961 [0.954, 0.968] | 0.982 [0.979, 0.985] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4025 | 0.900 [0.886, 0.913] | 0.958 [0.951, 0.965] | 0.982 [0.979, 0.986] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4048 | 0.899 [0.888, 0.910] | 0.961 [0.955, 0.966] | 0.981 [0.979, 0.984] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4111 | 0.911 [0.900, 0.921] | 0.960 [0.955, 0.965] | 0.978 [0.975, 0.981] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4460 | 0.898 [0.886, 0.910] | 0.947 [0.939, 0.954] | 0.974 [0.970, 0.978] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4465 | 0.902 [0.891, 0.913] | 0.939 [0.931, 0.947] | 0.970 [0.967, 0.974] |
| [small ResNet, mean pool](../variety_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4755 | 0.891 [0.879, 0.903] | 0.960 [0.953, 0.966] | 0.981 [0.977, 0.984] |
| [CNN + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| [CNN + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| [CNN + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2610 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] | 0.989 [0.986, 0.992] |
| [CNN + ECA, mean pool](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2237 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] | 0.988 [0.985, 0.991] |
| [CNN, attention pool](../variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2801 | 0.903 [0.886, 0.919] | 0.966 [0.958, 0.974] | 0.986 [0.983, 0.990] |
| [CNN, mean pool](../variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2691 | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] | 0.988 [0.985, 0.991] |
| [small ResNet + CBAM, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2089 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] | 0.990 [0.986, 0.993] |
| [small ResNet + CBAM, mean pool](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2045 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] | 0.988 [0.984, 0.991] |
| [small ResNet + ECA, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2812 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] | 0.985 [0.981, 0.989] |
| [small ResNet + ECA, mean pool](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2088 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| [small ResNet, attention pool](../variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2629 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] | 0.988 [0.984, 0.991] |
| [small ResNet, mean pool](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2627 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] | 0.989 [0.986, 0.992] |
