# Disease: results

Built by `report_runs.py` (repo root) from the single-task disease CNNs (pooled and within-variety); the six-head models are on [../moo_single_task_learning/RESULTS.md](../moo_single_task_learning/RESULTS.md). Same scores, intervals and selection rule as the repo's [RESULTS.md](../RESULTS.md), which picks among every category; what was trained is in [CONFIGURATIONS.md](CONFIGURATIONS.md).

**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each). The model reported for a task is the one whose seed-0 validation loss, averaged over the 5 folds, is lowest; its score is that one model on all 5 test rows. BA: balanced accuracy at P ≥ 0.5 (chance 0.5; variety 0.25). AUPRC: average precision (chance: the share of positive leaves). Brackets: 95% interval. **Highest test** is the best of many models on the test rows themselves, so optimistic. The variety-only rule guesses disease from the variety's disease rate alone.

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | lowest validation loss: BA [95% CI] · AUPRC [95% CI] | model (seeds) | highest test BA · AUPRC (optimistic) |
|---|---|---|---|---|---|---|---|
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 0.427 · 0.406 | **0.559 [0.540, 0.579] · 0.515 [0.484, 0.556]** | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) (5 seeds × 5 folds) | 0.603 · 0.532 |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 0.491 · 0.498 | **0.554 [0.534, 0.578] · 0.582 [0.544, 0.627]** | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) (5 seeds × 5 folds) | 0.586 · 0.605 |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 0.422 · 0.100 | **0.387 [0.320, 0.459] · 0.083 [0.080, 0.098]** | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25/final_report.md) (5 seeds × 5 folds) | 0.514 · 0.126 |
| [Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)](#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc) | 0.500 · 0.341 | 0.676 · 0.418 | 0.587 · 0.397 | 0.573 · 0.427 | **0.597 [0.578, 0.616] · 0.448 [0.426, 0.479]** | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_wd0.1_small_resnet/final_report.md) (5 seeds × 5 folds) | 0.632 · 0.490 |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 0.559 · 0.548 | **0.518 [0.474, 0.566] · 0.594 [0.547, 0.661]** | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) (5 seeds × 5 folds) | 0.550 · 0.624 |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 0.634 · 0.484 | **0.589 [0.535, 0.641] · 0.496 [0.427, 0.572]** | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) (5 seeds × 5 folds) | 0.628 · 0.522 |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 0.528 · 0.793 | **0.515 [0.464, 0.560] · 0.718 [0.689, 0.759]** | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet/final_report.md) (5 seeds × 5 folds) | 0.573 · 0.768 |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 0.641 · 0.792 | **0.676 [0.657, 0.695] · 0.844 [0.833, 0.856]** | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) (5 seeds × 5 folds) | 0.709 · 0.849 |
| [Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)](#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal) | 0.500 · 0.529 | 0.619 · 0.650 | 0.580 · 0.646 | 0.610 · 0.663 | **0.615 [0.592, 0.637] · 0.648 [0.623, 0.678]** | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) (5 seeds × 5 folds) | 0.625 · 0.659 |
| [Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)](#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998) | 0.500 · 0.529 | 0.609 · 0.647 | 0.590 · 0.640 | 0.585 · 0.637 | **0.573 [0.550, 0.596] · 0.645 [0.623, 0.673]** | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) (5 seeds × 5 folds) | 0.621 · 0.677 |

## Leafroll, Baco

Chance: BA 0.500, AUPRC 0.431.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7259 | 0.559 [0.540, 0.579] | 0.515 [0.484, 0.556] | 0.569 [0.547, 0.594] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7317 | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7342 | 0.576 [0.551, 0.603] | 0.501 [0.466, 0.560] | 0.574 [0.547, 0.600] |
| 4 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.7345 | 0.555 [0.516, 0.596] | 0.525 [0.488, 0.574] | 0.599 [0.567, 0.632] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7355 | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] | 0.553 [0.533, 0.573] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7379 | 0.553 [0.517, 0.587] | 0.512 [0.475, 0.553] | 0.567 [0.536, 0.598] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7391 | 0.546 [0.517, 0.574] | 0.509 [0.475, 0.561] | 0.575 [0.548, 0.602] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.7402 | 0.511 [0.479, 0.544] | 0.467 [0.443, 0.514] | 0.528 [0.508, 0.550] |
| 9 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7427 | 0.572 [0.546, 0.600] | 0.475 [0.450, 0.521] | 0.559 [0.539, 0.579] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.7427 | 0.584 [0.556, 0.612] | 0.487 [0.465, 0.532] | 0.558 [0.539, 0.577] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.7792 | 0.603 [0.570, 0.636] | 0.504 [0.466, 0.558] | 0.573 [0.545, 0.600] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7317 | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.7698 | 0.594 [0.570, 0.619] | 0.489 [0.459, 0.540] | 0.574 [0.552, 0.597] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.7553 | 0.592 [0.559, 0.624] | 0.509 [0.472, 0.572] | 0.594 [0.563, 0.625] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7355 | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] | 0.553 [0.533, 0.573] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-baco).

## Leafroll, Chardonnay

Chance: BA 0.500, AUPRC 0.488.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.6467 | 0.554 [0.534, 0.578] | 0.582 [0.544, 0.627] | 0.543 [0.516, 0.570] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6497 | 0.526 [0.490, 0.558] | 0.556 [0.514, 0.606] | 0.527 [0.496, 0.558] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6499 | 0.537 [0.506, 0.573] | 0.596 [0.559, 0.637] | 0.574 [0.541, 0.606] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6508 | 0.541 [0.513, 0.569] | 0.587 [0.548, 0.628] | 0.548 [0.519, 0.576] |
| 5 | [CNN, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay/final_report.md) | 5 seeds × 5 folds | 0.6544 | 0.553 [0.521, 0.585] | 0.582 [0.546, 0.626] | 0.545 [0.521, 0.570] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6553 | 0.564 [0.533, 0.596] | 0.571 [0.537, 0.612] | 0.550 [0.524, 0.573] |
| 7 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6579 | 0.566 [0.527, 0.602] | 0.557 [0.516, 0.624] | 0.555 [0.519, 0.590] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6583 | 0.564 [0.536, 0.592] | 0.605 [0.571, 0.646] | 0.568 [0.538, 0.597] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6586 | 0.565 [0.534, 0.597] | 0.575 [0.544, 0.615] | 0.551 [0.523, 0.579] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6591 | 0.545 [0.510, 0.581] | 0.577 [0.536, 0.623] | 0.551 [0.515, 0.586] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6887 | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.549 [0.527, 0.571] |
| 2 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6606 | 0.580 [0.548, 0.609] | 0.575 [0.541, 0.615] | 0.558 [0.527, 0.587] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6970 | 0.576 [0.547, 0.604] | 0.577 [0.549, 0.614] | 0.578 [0.551, 0.605] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.6893 | 0.576 [0.543, 0.607] | 0.589 [0.547, 0.646] | 0.575 [0.543, 0.608] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6627 | 0.573 [0.545, 0.604] | 0.591 [0.549, 0.641] | 0.574 [0.542, 0.608] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-chardonnay).

## Leafroll, Vidal

Chance: BA 0.500, AUPRC 0.104.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25/final_report.md) | 5 seeds × 5 folds | 1.0732 | 0.387 [0.320, 0.459] | 0.083 [0.080, 0.098] | 0.379 [0.334, 0.430] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.0785 | 0.418 [0.353, 0.490] | 0.085 [0.080, 0.106] | 0.384 [0.322, 0.453] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0828 | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0896 | 0.465 [0.417, 0.512] | 0.102 [0.095, 0.132] | 0.459 [0.415, 0.503] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.0935 | 0.429 [0.362, 0.507] | 0.105 [0.096, 0.134] | 0.449 [0.389, 0.513] |
| 6 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 1.0962 | 0.478 [0.420, 0.543] | 0.106 [0.089, 0.171] | 0.430 [0.365, 0.496] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1017 | 0.433 [0.369, 0.496] | 0.093 [0.085, 0.141] | 0.426 [0.383, 0.473] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1026 | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 9 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 1.1073 | 0.453 [0.381, 0.518] | 0.092 [0.082, 0.122] | 0.428 [0.357, 0.500] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1119 | 0.428 [0.357, 0.497] | 0.084 [0.079, 0.105] | 0.381 [0.321, 0.444] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 1.1954 | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] | 0.476 [0.394, 0.569] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1026 | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 3 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 1.1991 | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0828 | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1215 | 0.492 [0.419, 0.569] | 0.106 [0.092, 0.164] | 0.469 [0.399, 0.547] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-vidal).

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)

Chance: BA 0.500, AUPRC 0.341.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8025 | 0.597 [0.578, 0.616] | 0.448 [0.426, 0.479] | 0.639 [0.622, 0.657] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8147 | 0.600 [0.579, 0.620] | 0.442 [0.419, 0.473] | 0.634 [0.616, 0.652] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8155 | 0.619 [0.597, 0.639] | 0.474 [0.446, 0.513] | 0.661 [0.641, 0.681] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8181 | 0.610 [0.588, 0.631] | 0.461 [0.432, 0.501] | 0.642 [0.621, 0.664] |
| 5 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.8182 | 0.604 [0.584, 0.624] | 0.464 [0.438, 0.499] | 0.654 [0.636, 0.674] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8192 | 0.595 [0.577, 0.614] | 0.447 [0.423, 0.478] | 0.629 [0.610, 0.649] |
| 7 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.8200 | 0.585 [0.567, 0.602] | 0.467 [0.440, 0.503] | 0.626 [0.608, 0.645] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.8214 | 0.618 [0.596, 0.640] | 0.473 [0.444, 0.511] | 0.658 [0.637, 0.679] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8215 | 0.603 [0.582, 0.623] | 0.458 [0.432, 0.494] | 0.632 [0.614, 0.652] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8219 | 0.584 [0.563, 0.604] | 0.445 [0.422, 0.481] | 0.632 [0.612, 0.652] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8383 | 0.632 [0.608, 0.655] | 0.490 [0.462, 0.523] | 0.660 [0.641, 0.679] |
| 2 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8816 | 0.630 [0.606, 0.652] | 0.423 [0.400, 0.457] | 0.633 [0.609, 0.656] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8267 | 0.627 [0.607, 0.647] | 0.463 [0.442, 0.496] | 0.662 [0.643, 0.683] |
| 4 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.8367 | 0.626 [0.604, 0.647] | 0.473 [0.446, 0.510] | 0.666 [0.648, 0.684] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8238 | 0.621 [0.599, 0.644] | 0.456 [0.435, 0.488] | 0.651 [0.632, 0.668] |

All 56 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc).

## Red blotch, Baco

Chance: BA 0.500, AUPRC 0.544.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.5916 | 0.518 [0.474, 0.566] | 0.594 [0.547, 0.661] | 0.535 [0.482, 0.591] |
| 2 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5961 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 3 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.5983 | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] |
| 4 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.5998 | 0.526 [0.482, 0.574] | 0.590 [0.544, 0.656] | 0.529 [0.478, 0.586] |
| 5 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.6003 | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] |
| 6 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6018 | 0.513 [0.468, 0.560] | 0.596 [0.551, 0.655] | 0.531 [0.483, 0.583] |
| 7 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6033 | 0.512 [0.466, 0.561] | 0.592 [0.547, 0.657] | 0.537 [0.481, 0.595] |
| 8 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6037 | 0.521 [0.474, 0.567] | 0.585 [0.537, 0.657] | 0.513 [0.458, 0.572] |
| 9 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6050 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |
| 10 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6070 | 0.496 [0.443, 0.547] | 0.572 [0.529, 0.636] | 0.507 [0.455, 0.561] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5961 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6148 | 0.541 [0.490, 0.594] | 0.549 [0.508, 0.608] | 0.507 [0.446, 0.570] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.6112 | 0.540 [0.488, 0.592] | 0.552 [0.510, 0.610] | 0.510 [0.448, 0.574] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6141 | 0.539 [0.493, 0.586] | 0.566 [0.527, 0.628] | 0.514 [0.464, 0.565] |
| 5 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6050 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-baco).

## Red blotch, Chardonnay

Chance: BA 0.500, AUPRC 0.352.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.8130 | 0.589 [0.535, 0.641] | 0.496 [0.427, 0.572] | 0.576 [0.522, 0.627] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8139 | 0.548 [0.493, 0.602] | 0.472 [0.403, 0.550] | 0.542 [0.480, 0.600] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8143 | 0.575 [0.518, 0.628] | 0.493 [0.421, 0.574] | 0.560 [0.498, 0.618] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8144 | 0.553 [0.498, 0.605] | 0.489 [0.419, 0.569] | 0.561 [0.499, 0.617] |
| 5 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.8152 | 0.554 [0.504, 0.605] | 0.461 [0.397, 0.538] | 0.541 [0.481, 0.597] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8158 | 0.570 [0.517, 0.624] | 0.481 [0.411, 0.562] | 0.540 [0.475, 0.602] |
| 7 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.8182 | 0.572 [0.517, 0.624] | 0.483 [0.414, 0.561] | 0.559 [0.502, 0.613] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8183 | 0.604 [0.552, 0.654] | 0.502 [0.432, 0.583] | 0.568 [0.510, 0.624] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8187 | 0.537 [0.483, 0.593] | 0.472 [0.402, 0.552] | 0.546 [0.486, 0.605] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.8201 | 0.541 [0.485, 0.597] | 0.459 [0.394, 0.539] | 0.551 [0.490, 0.608] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.8357 | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] | 0.617 [0.555, 0.674] |
| 2 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8374 | 0.626 [0.578, 0.673] | 0.490 [0.427, 0.575] | 0.609 [0.555, 0.658] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.8414 | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.579 [0.522, 0.634] |
| 4 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.8540 | 0.611 [0.555, 0.667] | 0.479 [0.409, 0.563] | 0.599 [0.532, 0.661] |
| 5 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8279 | 0.611 [0.560, 0.663] | 0.476 [0.412, 0.554] | 0.597 [0.543, 0.648] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-chardonnay).

## Red blotch, Vidal

Chance: BA 0.500, AUPRC 0.692.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3836 | 0.515 [0.464, 0.560] | 0.718 [0.689, 0.759] | 0.530 [0.482, 0.576] |
| 2 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3855 | 0.510 [0.466, 0.554] | 0.719 [0.681, 0.770] | 0.535 [0.483, 0.583] |
| 3 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3879 | 0.505 [0.450, 0.558] | 0.747 [0.709, 0.786] | 0.532 [0.474, 0.590] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3885 | 0.498 [0.448, 0.545] | 0.715 [0.687, 0.754] | 0.524 [0.478, 0.569] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3919 | 0.546 [0.490, 0.600] | 0.752 [0.708, 0.802] | 0.577 [0.517, 0.635] |
| 6 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3921 | 0.500 [0.454, 0.546] | 0.742 [0.702, 0.781] | 0.524 [0.466, 0.576] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3925 | 0.508 [0.455, 0.559] | 0.730 [0.695, 0.780] | 0.543 [0.488, 0.594] |
| 8 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.3934 | 0.521 [0.470, 0.571] | 0.740 [0.700, 0.778] | 0.508 [0.448, 0.563] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3942 | 0.524 [0.471, 0.575] | 0.726 [0.690, 0.775] | 0.555 [0.498, 0.612] |
| 10 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3943 | 0.504 [0.453, 0.555] | 0.746 [0.709, 0.786] | 0.544 [0.486, 0.599] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.3948 | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3980 | 0.570 [0.513, 0.625] | 0.753 [0.711, 0.808] | 0.598 [0.540, 0.655] |
| 3 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.3984 | 0.561 [0.509, 0.612] | 0.768 [0.728, 0.814] | 0.587 [0.532, 0.644] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4039 | 0.549 [0.503, 0.594] | 0.739 [0.702, 0.787] | 0.574 [0.521, 0.623] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](../disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.4017 | 0.548 [0.495, 0.598] | 0.732 [0.697, 0.780] | 0.552 [0.500, 0.606] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-vidal).

## Red blotch, pooled, all 998 leaves

Chance: BA 0.500, AUPRC 0.638.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4015 | 0.676 [0.657, 0.695] | 0.844 [0.833, 0.856] | 0.755 [0.741, 0.769] |
| 2 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4101 | 0.676 [0.655, 0.696] | 0.838 [0.826, 0.853] | 0.753 [0.738, 0.768] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4116 | 0.691 [0.671, 0.711] | 0.844 [0.834, 0.854] | 0.760 [0.745, 0.775] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4125 | 0.681 [0.663, 0.698] | 0.844 [0.834, 0.853] | 0.758 [0.744, 0.772] |
| 5 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4131 | 0.686 [0.667, 0.703] | 0.842 [0.832, 0.853] | 0.756 [0.740, 0.771] |
| 6 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb/final_report.md) | 5 seeds × 5 folds | 0.4153 | 0.671 [0.652, 0.689] | 0.832 [0.823, 0.842] | 0.742 [0.728, 0.757] |
| 7 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4159 | 0.671 [0.651, 0.690] | 0.832 [0.821, 0.844] | 0.738 [0.723, 0.753] |
| 8 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4164 | 0.689 [0.670, 0.709] | 0.841 [0.832, 0.852] | 0.759 [0.744, 0.774] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4175 | 0.687 [0.669, 0.704] | 0.838 [0.829, 0.849] | 0.754 [0.739, 0.769] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4179 | 0.687 [0.667, 0.705] | 0.841 [0.831, 0.851] | 0.760 [0.744, 0.775] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4258 | 0.709 [0.691, 0.727] | 0.845 [0.836, 0.855] | 0.760 [0.745, 0.774] |
| 2 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4208 | 0.706 [0.687, 0.724] | 0.847 [0.838, 0.857] | 0.766 [0.751, 0.781] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4212 | 0.703 [0.685, 0.721] | 0.847 [0.837, 0.859] | 0.760 [0.744, 0.775] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4259 | 0.702 [0.684, 0.720] | 0.845 [0.835, 0.858] | 0.763 [0.748, 0.778] |
| 5 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4297 | 0.700 [0.681, 0.717] | 0.841 [0.831, 0.851] | 0.751 [0.736, 0.765] |

All 73 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-pooled-all-998-leaves).

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

Chance: BA 0.500, AUPRC 0.529.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.5943 | 0.615 [0.592, 0.637] | 0.648 [0.623, 0.678] | 0.652 [0.630, 0.674] |
| 2 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.5976 | 0.616 [0.593, 0.638] | 0.658 [0.632, 0.688] | 0.652 [0.629, 0.675] |
| 3 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.5976 | 0.617 [0.592, 0.643] | 0.654 [0.629, 0.680] | 0.651 [0.629, 0.672] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5978 | 0.614 [0.593, 0.636] | 0.659 [0.632, 0.692] | 0.651 [0.629, 0.673] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.5980 | 0.602 [0.578, 0.625] | 0.634 [0.610, 0.661] | 0.633 [0.611, 0.654] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](../disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.5986 | 0.618 [0.596, 0.639] | 0.657 [0.629, 0.685] | 0.646 [0.624, 0.666] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.5989 | 0.592 [0.568, 0.615] | 0.639 [0.614, 0.669] | 0.627 [0.604, 0.650] |
| 8 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.6006 | 0.609 [0.587, 0.630] | 0.659 [0.632, 0.688] | 0.648 [0.626, 0.671] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6013 | 0.607 [0.586, 0.628] | 0.625 [0.602, 0.654] | 0.635 [0.613, 0.657] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal/final_report.md) | 5 seeds × 5 folds | 0.6013 | 0.604 [0.582, 0.626] | 0.654 [0.628, 0.682] | 0.642 [0.620, 0.663] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6047 | 0.625 [0.605, 0.643] | 0.639 [0.615, 0.666] | 0.647 [0.627, 0.668] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.6056 | 0.623 [0.603, 0.641] | 0.644 [0.619, 0.673] | 0.640 [0.618, 0.663] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6102 | 0.620 [0.598, 0.641] | 0.652 [0.626, 0.684] | 0.652 [0.628, 0.674] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6038 | 0.619 [0.598, 0.640] | 0.641 [0.616, 0.670] | 0.646 [0.626, 0.667] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6021 | 0.618 [0.595, 0.640] | 0.656 [0.629, 0.687] | 0.650 [0.629, 0.673] |

All 46 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal).

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

Chance: BA 0.500, AUPRC 0.529.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4015 | 0.573 [0.550, 0.596] | 0.645 [0.623, 0.673] | 0.654 [0.634, 0.674] |
| 2 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4101 | 0.588 [0.564, 0.613] | 0.646 [0.619, 0.677] | 0.652 [0.631, 0.673] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](../disease_classification/cnn/results/all_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4116 | 0.597 [0.573, 0.621] | 0.647 [0.624, 0.675] | 0.655 [0.634, 0.677] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4125 | 0.575 [0.554, 0.596] | 0.649 [0.627, 0.673] | 0.648 [0.627, 0.670] |
| 5 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4131 | 0.586 [0.564, 0.607] | 0.652 [0.630, 0.680] | 0.651 [0.629, 0.673] |
| 6 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb/final_report.md) | 5 seeds × 5 folds | 0.4153 | 0.583 [0.561, 0.605] | 0.648 [0.628, 0.672] | 0.643 [0.622, 0.663] |
| 7 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4159 | 0.591 [0.567, 0.613] | 0.661 [0.638, 0.686] | 0.644 [0.623, 0.664] |
| 8 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4164 | 0.603 [0.579, 0.627] | 0.655 [0.631, 0.682] | 0.655 [0.634, 0.677] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4175 | 0.589 [0.568, 0.608] | 0.646 [0.623, 0.672] | 0.644 [0.622, 0.667] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4179 | 0.606 [0.581, 0.629] | 0.659 [0.634, 0.684] | 0.655 [0.633, 0.677] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4208 | 0.621 [0.599, 0.643] | 0.660 [0.636, 0.687] | 0.666 [0.644, 0.688] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](../disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4271 | 0.619 [0.599, 0.640] | 0.647 [0.621, 0.678] | 0.653 [0.631, 0.674] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](../disease_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4258 | 0.618 [0.595, 0.640] | 0.658 [0.635, 0.682] | 0.658 [0.637, 0.679] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4259 | 0.616 [0.594, 0.638] | 0.662 [0.638, 0.692] | 0.664 [0.643, 0.687] |
| 5 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../disease_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.4263 | 0.612 [0.589, 0.635] | 0.661 [0.637, 0.689] | 0.663 [0.643, 0.683] |

All 73 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998).
