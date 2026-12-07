# MOO (six-head models): results

Built by `report_runs.py` (repo root) from the six-head models (one network, four variety heads + red blotch + leafroll, eight ways of combining their gradients). Their variety head is chosen among six-head models only, since its loss differs from the variety CNNs'. Same scores, intervals and selection rule as the repo's [RESULTS.md](../RESULTS.md), which picks among every category; what was trained is in [CONFIGURATIONS.md](CONFIGURATIONS.md).

**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each). The model reported for a task is the one whose seed-0 validation loss, averaged over the 5 folds, is lowest; its score is that one model on all 5 test rows. BA: balanced accuracy at P ≥ 0.5 (chance 0.5; variety 0.25). AUPRC: average precision (chance: the share of positive leaves). Brackets: 95% interval. **Highest test** is the best of many models on the test rows themselves, so optimistic. The variety-only rule guesses disease from the variety's disease rate alone.

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | lowest validation loss: BA [95% CI] · AUPRC [95% CI] | model (seeds) | highest test BA · AUPRC (optimistic) |
|---|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 0.675 · 0.693 | **0.927 [0.917, 0.938] · 0.983 [0.978, 0.987]** | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) (seed 0 on all 5 folds) | 0.928 · 0.983 |
| [Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)](#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc) | 0.500 · 0.341 | 0.676 · 0.418 | 0.587 · 0.397 | 0.573 · 0.427 | **0.607 [0.592, 0.621] · 0.493 [0.469, 0.526]** | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) (seed 0 on all 5 folds) | 0.687 · 0.545 |
| [Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)](#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0.637 · 0.365 | **0.588 [0.573, 0.603] · 0.317 [0.303, 0.337]** | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) (seed 0 on all 5 folds) | 0.752 · 0.520 |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 0.641 · 0.792 | **0.676 [0.666, 0.686] · 0.843 [0.838, 0.850]** | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) (seed 0 on all 5 folds) | 0.715 · 0.863 |
| [Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)](#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998) | 0.500 · 0.529 | 0.609 · 0.647 | 0.590 · 0.640 | 0.585 · 0.637 | **0.573 [0.561, 0.586] · 0.646 [0.629, 0.667]** | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) (seed 0 on all 5 folds) | 0.632 · 0.681 |

## Variety (4 classes), all 998 leaves

Chance: BA 0.250, AUPRC 0.250.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.5061 | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |
| 2 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.01/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.5324 | 0.881 [0.867, 0.894] | 0.954 [0.944, 0.964] | 0.982 [0.978, 0.985] |
| 3 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.5444 | 0.888 [0.873, 0.903] | 0.970 [0.963, 0.976] | 0.988 [0.986, 0.990] |
| 4 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.6056 | 0.906 [0.894, 0.918] | 0.971 [0.963, 0.977] | 0.987 [0.984, 0.990] |
| 5 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd0.005/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.6416 | 0.902 [0.888, 0.916] | 0.959 [0.951, 0.966] | 0.982 [0.978, 0.985] |
| 6 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.6436 | 0.904 [0.892, 0.915] | 0.967 [0.962, 0.973] | 0.985 [0.982, 0.988] |
| 7 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.6686 | 0.914 [0.901, 0.928] | 0.967 [0.959, 0.975] | 0.986 [0.983, 0.990] |
| 8 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 2, 4; seeds 0–4 on folds 1, 3, 5 | 0.6749 | 0.889 [0.877, 0.901] | 0.971 [0.966, 0.975] | 0.988 [0.986, 0.990] |
| 9 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.6771 | 0.921 [0.911, 0.931] | 0.982 [0.977, 0.986] | 0.992 [0.990, 0.994] |
| 10 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.7051 | 0.896 [0.883, 0.908] | 0.949 [0.939, 0.959] | 0.979 [0.975, 0.982] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.9865 | 0.928 [0.916, 0.941] | 0.962 [0.954, 0.970] | 0.987 [0.984, 0.990] |
| 2 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd5e-05/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.7501 | 0.928 [0.919, 0.937] | 0.963 [0.959, 0.968] | 0.983 [0.980, 0.985] |
| 3 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.5061 | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |
| 4 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.8297 | 0.923 [0.909, 0.937] | 0.958 [0.946, 0.970] | 0.981 [0.975, 0.986] |
| 5 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.6771 | 0.921 [0.911, 0.931] | 0.982 [0.977, 0.986] | 0.992 [0.990, 0.994] |

All 748 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#variety-4-classes-all-998-leaves).

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)

Chance: BA 0.500, AUPRC 0.341.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7728 | 0.607 [0.592, 0.621] | 0.493 [0.469, 0.526] | 0.679 [0.667, 0.691] |
| 2 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7736 | 0.651 [0.634, 0.667] | 0.467 [0.442, 0.499] | 0.670 [0.654, 0.686] |
| 3 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7737 | 0.632 [0.618, 0.646] | 0.503 [0.479, 0.530] | 0.671 [0.656, 0.684] |
| 4 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3 | 0.7738 | 0.612 [0.601, 0.622] | 0.500 [0.477, 0.525] | 0.679 [0.668, 0.691] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7766 | 0.634 [0.621, 0.648] | 0.508 [0.485, 0.534] | 0.691 [0.678, 0.703] |
| 6 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7778 | 0.624 [0.611, 0.636] | 0.515 [0.488, 0.542] | 0.672 [0.659, 0.685] |
| 7 | [six-head CNN, SGD, OSNMF-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on folds 2, 3; seeds 0–4 on folds 1, 4, 5 | 0.7780 | 0.631 [0.621, 0.641] | 0.510 [0.487, 0.539] | 0.698 [0.687, 0.709] |
| 8 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7781 | 0.634 [0.623, 0.644] | 0.496 [0.477, 0.518] | 0.674 [0.662, 0.685] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.7788 | 0.616 [0.600, 0.631] | 0.488 [0.468, 0.514] | 0.675 [0.661, 0.689] |
| 10 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.7791 | 0.630 [0.614, 0.645] | 0.501 [0.478, 0.529] | 0.683 [0.670, 0.696] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.8481 | 0.687 [0.675, 0.699] | 0.513 [0.495, 0.536] | 0.721 [0.707, 0.735] |
| 2 | [six-head CNN, SGD, MGDA-LGN · 204 bands · SGD lr 0.03, weight decay 0.005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.03_wd0.005/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.8141 | 0.681 [0.664, 0.696] | 0.482 [0.462, 0.510] | 0.691 [0.675, 0.706] |
| 3 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.8009 | 0.680 [0.666, 0.694] | 0.506 [0.478, 0.540] | 0.713 [0.699, 0.726] |
| 4 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.8005 | 0.679 [0.664, 0.695] | 0.511 [0.488, 0.539] | 0.712 [0.698, 0.725] |
| 5 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001/final_report.md) | seed 0 on all 5 folds | 0.8223 | 0.678 [0.657, 0.699] | 0.488 [0.463, 0.522] | 0.699 [0.681, 0.717] |

All 748 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc).

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)

Chance: BA 0.500, AUPRC 0.257.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7728 | 0.588 [0.573, 0.603] | 0.317 [0.303, 0.337] | 0.637 [0.621, 0.654] |
| 2 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7736 | 0.685 [0.669, 0.700] | 0.356 [0.345, 0.372] | 0.702 [0.690, 0.714] |
| 3 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7737 | 0.687 [0.672, 0.699] | 0.470 [0.444, 0.500] | 0.713 [0.699, 0.727] |
| 4 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3 | 0.7738 | 0.688 [0.679, 0.697] | 0.489 [0.467, 0.516] | 0.760 [0.751, 0.770] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7766 | 0.677 [0.664, 0.690] | 0.384 [0.371, 0.403] | 0.716 [0.705, 0.728] |
| 6 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7778 | 0.673 [0.661, 0.684] | 0.492 [0.468, 0.519] | 0.736 [0.726, 0.747] |
| 7 | [six-head CNN, SGD, OSNMF-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on folds 2, 3; seeds 0–4 on folds 1, 4, 5 | 0.7780 | 0.711 [0.702, 0.720] | 0.498 [0.478, 0.526] | 0.773 [0.764, 0.782] |
| 8 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7781 | 0.694 [0.684, 0.703] | 0.488 [0.469, 0.511] | 0.767 [0.757, 0.775] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.7788 | 0.672 [0.657, 0.688] | 0.438 [0.416, 0.463] | 0.727 [0.714, 0.738] |
| 10 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.7791 | 0.686 [0.672, 0.700] | 0.476 [0.453, 0.505] | 0.739 [0.727, 0.750] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5 | 0.8493 | 0.752 [0.739, 0.764] | 0.452 [0.433, 0.477] | 0.763 [0.752, 0.773] |
| 2 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.03/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7988 | 0.750 [0.734, 0.766] | 0.493 [0.471, 0.520] | 0.773 [0.763, 0.782] |
| 3 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.8009 | 0.748 [0.734, 0.760] | 0.493 [0.468, 0.526] | 0.778 [0.768, 0.787] |
| 4 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.8109 | 0.747 [0.732, 0.763] | 0.483 [0.464, 0.508] | 0.769 [0.757, 0.781] |
| 5 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.01_wd5e-05/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.8073 | 0.747 [0.731, 0.763] | 0.489 [0.464, 0.516] | 0.762 [0.750, 0.773] |

All 748 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only).

## Red blotch, pooled, all 998 leaves

Chance: BA 0.500, AUPRC 0.638.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.3999 | 0.676 [0.666, 0.686] | 0.843 [0.838, 0.850] | 0.748 [0.739, 0.756] |
| 2 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5 | 0.3999 | 0.681 [0.667, 0.695] | 0.842 [0.834, 0.850] | 0.753 [0.741, 0.763] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4002 | 0.702 [0.688, 0.716] | 0.840 [0.830, 0.850] | 0.755 [0.743, 0.766] |
| 4 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4003 | 0.686 [0.671, 0.700] | 0.848 [0.840, 0.855] | 0.748 [0.739, 0.757] |
| 5 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4004 | 0.702 [0.688, 0.716] | 0.851 [0.842, 0.860] | 0.756 [0.746, 0.766] |
| 6 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.4005 | 0.665 [0.649, 0.680] | 0.848 [0.838, 0.857] | 0.747 [0.735, 0.758] |
| 7 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.4007 | 0.676 [0.664, 0.687] | 0.847 [0.839, 0.854] | 0.748 [0.738, 0.757] |
| 8 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4009 | 0.689 [0.676, 0.701] | 0.849 [0.841, 0.856] | 0.756 [0.746, 0.766] |
| 9 | [six-head CNN, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.0003/final_report.md) | seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4 | 0.4010 | 0.685 [0.671, 0.699] | 0.841 [0.829, 0.853] | 0.758 [0.747, 0.769] |
| 10 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4011 | 0.703 [0.690, 0.717] | 0.856 [0.849, 0.863] | 0.768 [0.758, 0.778] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4118 | 0.715 [0.698, 0.731] | 0.843 [0.832, 0.854] | 0.771 [0.758, 0.784] |
| 2 | [six-head CNN, SGD, MGDA-LGN · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4107 | 0.714 [0.702, 0.726] | 0.862 [0.855, 0.870] | 0.774 [0.765, 0.784] |
| 3 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.4101 | 0.712 [0.696, 0.726] | 0.859 [0.850, 0.868] | 0.766 [0.756, 0.777] |
| 4 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4129 | 0.710 [0.697, 0.722] | 0.853 [0.844, 0.862] | 0.758 [0.747, 0.768] |
| 5 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.4130 | 0.710 [0.697, 0.722] | 0.843 [0.834, 0.853] | 0.752 [0.741, 0.764] |

All 748 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-pooled-all-998-leaves).

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

Chance: BA 0.500, AUPRC 0.529.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.3999 | 0.573 [0.561, 0.586] | 0.646 [0.629, 0.667] | 0.627 [0.614, 0.640] |
| 2 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5 | 0.3999 | 0.593 [0.575, 0.612] | 0.657 [0.639, 0.677] | 0.642 [0.626, 0.659] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4002 | 0.603 [0.585, 0.620] | 0.637 [0.615, 0.663] | 0.643 [0.626, 0.659] |
| 4 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4003 | 0.582 [0.563, 0.599] | 0.634 [0.614, 0.657] | 0.626 [0.612, 0.641] |
| 5 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4004 | 0.602 [0.585, 0.619] | 0.626 [0.608, 0.651] | 0.639 [0.624, 0.654] |
| 6 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.4005 | 0.591 [0.573, 0.608] | 0.632 [0.608, 0.661] | 0.633 [0.616, 0.649] |
| 7 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.4007 | 0.568 [0.553, 0.581] | 0.631 [0.613, 0.652] | 0.625 [0.611, 0.638] |
| 8 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4009 | 0.601 [0.585, 0.616] | 0.637 [0.614, 0.662] | 0.642 [0.626, 0.657] |
| 9 | [six-head CNN, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../moo_single_task_learning/results/small_cnn_adamw_lr0.0003/final_report.md) | seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4 | 0.4010 | 0.581 [0.564, 0.598] | 0.645 [0.626, 0.667] | 0.652 [0.636, 0.668] |
| 10 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4011 | 0.598 [0.581, 0.615] | 0.662 [0.644, 0.685] | 0.661 [0.646, 0.676] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4118 | 0.632 [0.610, 0.652] | 0.675 [0.654, 0.700] | 0.680 [0.662, 0.697] |
| 2 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4050 | 0.630 [0.611, 0.648] | 0.648 [0.628, 0.675] | 0.651 [0.633, 0.668] |
| 3 | [six-head CNN, SGD, MGDA · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4140 | 0.629 [0.613, 0.645] | 0.651 [0.631, 0.674] | 0.646 [0.630, 0.662] |
| 4 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001/final_report.md) | seed 0 on all 5 folds | 0.4133 | 0.628 [0.608, 0.648] | 0.669 [0.647, 0.697] | 0.671 [0.654, 0.688] |
| 5 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](../moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4023 | 0.628 [0.613, 0.643] | 0.662 [0.647, 0.680] | 0.659 [0.646, 0.672] |

All 748 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998).
