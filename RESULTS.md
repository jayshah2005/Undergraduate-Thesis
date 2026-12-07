# Results: balanced accuracy and AUPRC, models chosen on validation loss

Built by `report_runs.py` from the saved predictions of 1329 trained models (every CNN, single-task and six-head, every tuning-grid setting, 204 bands and RGB). The planned comparisons, with their ✓/✗ marks, are on [COMPARISONS.md](COMPARISONS.md); every model ranked is on [ALL_RUNS.md](ALL_RUNS.md); each run folder has its own `final_report.md` and `metrics.md`.

**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each). **Balanced accuracy (BA)**: the mean of the share of diseased leaves found and the share of healthy leaves found, calling a leaf diseased at P ≥ 0.5; chance 0.5 (variety: the mean share of each variety found, chance 0.25). **AUPRC**: area under the precision-recall curve (average precision); chance is the share of diseased leaves, so it differs per task (given in the table). Brackets: 95% interval from 2000 resamples of leaves within each field row × class.

**One model per task, chosen on validation loss, never on the test rows.** Each fold trains on three rows, stops early on the next row (its validation row), and is scored on the held-out test row. The model reported for a task is the one whose seed-0 validation loss, averaged over the 5 folds, is lowest; its score is that one model on all 5 test rows. Candidates are every finished model of the task whose loss is comparable: variety, the variety CNNs (the six-head variety heads use a different loss, so they are listed but never chosen); disease, the single-task CNNs and the six-head disease head (the same class-weighted cross-entropy on the same leaves). **Highest test score** is the best of hundreds of models on the test rows themselves; it is optimistic, since picking the maximum of many noisy scores overstates how a model does on new leaves. The **variety-only rule** guesses a leaf's disease from its variety's disease rate alone; a pooled model must beat it to show it sees the disease rather than the variety.

## Score per task

BA · AUPRC. Leafroll's planned rows leave out Cab Franc (1 leaf with leafroll in 250). The row "Cab Franc included" was added on request: only the six-head models predicted Cab Franc leaves, and their leafroll validation loss leaves Cab Franc out, so the choice there ignores the Cab Franc leaves it is scored on; since Cab Franc is almost all negative, recognising it raises every score, the rule's too. The row "scored without Cab Franc" uses the same models and validation losses as all 998 leaves, so it makes the same choice.

| task | chance | variety-only rule | logistic regression (204 bands) | lowest validation loss: BA [95% CI] · AUPRC [95% CI] | model (seeds) | highest test BA · AUPRC (optimistic) |
|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | **0.937 [0.922, 0.951] · 0.981 [0.974, 0.987]** | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) (5 seeds × 5 folds) | 0.937 · 0.983 |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | **0.559 [0.540, 0.579] · 0.515 [0.484, 0.556]** | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) (5 seeds × 5 folds) | 0.603 · 0.532 |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | **0.554 [0.534, 0.578] · 0.582 [0.544, 0.627]** | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) (5 seeds × 5 folds) | 0.586 · 0.605 |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | **0.387 [0.320, 0.459] · 0.083 [0.080, 0.098]** | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25/final_report.md) (5 seeds × 5 folds) | 0.514 · 0.126 |
| [Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)](#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc) | 0.500 · 0.341 | 0.676 · 0.418 | 0.587 · 0.397 | **0.607 [0.592, 0.621] · 0.493 [0.469, 0.526]** | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) (seed 0 on all 5 folds) | 0.687 · 0.545 |
| [Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)](#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | **0.588 [0.573, 0.603] · 0.317 [0.303, 0.337]** | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) (seed 0 on all 5 folds) | 0.752 · 0.520 |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | **0.518 [0.474, 0.566] · 0.594 [0.547, 0.661]** | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) (5 seeds × 5 folds) | 0.550 · 0.624 |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | **0.589 [0.535, 0.641] · 0.496 [0.427, 0.572]** | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) (5 seeds × 5 folds) | 0.628 · 0.522 |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | **0.515 [0.464, 0.560] · 0.718 [0.689, 0.759]** | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet/final_report.md) (5 seeds × 5 folds) | 0.573 · 0.768 |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | **0.676 [0.666, 0.686] · 0.843 [0.838, 0.850]** | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) (seed 0 on all 5 folds) | 0.715 · 0.863 |
| [Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)](#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal) | 0.500 · 0.529 | 0.619 · 0.650 | 0.580 · 0.646 | **0.615 [0.592, 0.637] · 0.648 [0.623, 0.678]** | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) (5 seeds × 5 folds) | 0.625 · 0.659 |
| [Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)](#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998) | 0.500 · 0.529 | 0.609 · 0.647 | 0.590 · 0.640 | **0.573 [0.561, 0.586] · 0.646 [0.629, 0.667]** | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) (seed 0 on all 5 folds) | 0.632 · 0.681 |

## Variety (4 classes), all 998 leaves

Chance: BA 0.250, AUPRC 0.250. References: logistic regression (204 bands) BA 0.885 [0.870, 0.900], AUPRC 0.963 [0.954, 0.971]; logistic regression (RGB) BA 0.675 [0.649, 0.702], AUPRC 0.693 [0.667, 0.724].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.1906 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] | 0.984 [0.982, 0.987] |
| 3 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 4 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.2045 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] | 0.988 [0.984, 0.991] |
| 5 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.2088 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| 6 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.2089 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] | 0.990 [0.986, 0.993] |
| 7 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.2237 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] | 0.988 [0.985, 0.991] |
| 8 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.2370 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] | 0.988 [0.986, 0.990] |
| 9 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.2610 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] | 0.989 [0.986, 0.992] |
| 10 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.2627 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] | 0.989 [0.986, 0.992] |

748 models have no comparable validation loss (six-head variety heads) and are not ranked here; they are on ALL_RUNS.md.

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | not comparable | 0.928 [0.916, 0.941] | 0.962 [0.954, 0.970] | 0.987 [0.984, 0.990] |
| 4 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003_wd5e-05/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | not comparable | 0.928 [0.919, 0.937] | 0.963 [0.959, 0.968] | 0.983 [0.980, 0.985] |
| 5 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | not comparable | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | not comparable | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |
| 2 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | not comparable | 0.921 [0.911, 0.931] | 0.982 [0.977, 0.986] | 0.992 [0.990, 0.994] |
| 3 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 4 | [six-head small ResNet, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | not comparable | 0.896 [0.882, 0.909] | 0.979 [0.973, 0.984] | 0.991 [0.989, 0.994] |
| 5 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |

All 806 models: [ALL_RUNS.md](ALL_RUNS.md#variety-4-classes-all-998-leaves).

## Leafroll, Baco

Chance: BA 0.500, AUPRC 0.431. References: logistic regression (204 bands) BA 0.438 [0.385, 0.493], AUPRC 0.424 [0.383, 0.491]; logistic regression (RGB) BA 0.427 [0.380, 0.474], AUPRC 0.406 [0.383, 0.452].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7259 | 0.559 [0.540, 0.579] | 0.515 [0.484, 0.556] | 0.569 [0.547, 0.594] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7317 | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7342 | 0.576 [0.551, 0.603] | 0.501 [0.466, 0.560] | 0.574 [0.547, 0.600] |
| 4 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.7345 | 0.555 [0.516, 0.596] | 0.525 [0.488, 0.574] | 0.599 [0.567, 0.632] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7355 | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] | 0.553 [0.533, 0.573] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7379 | 0.553 [0.517, 0.587] | 0.512 [0.475, 0.553] | 0.567 [0.536, 0.598] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7391 | 0.546 [0.517, 0.574] | 0.509 [0.475, 0.561] | 0.575 [0.548, 0.602] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.7402 | 0.511 [0.479, 0.544] | 0.467 [0.443, 0.514] | 0.528 [0.508, 0.550] |
| 9 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7427 | 0.572 [0.546, 0.600] | 0.475 [0.450, 0.521] | 0.559 [0.539, 0.579] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.7427 | 0.584 [0.556, 0.612] | 0.487 [0.465, 0.532] | 0.558 [0.539, 0.577] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.7792 | 0.603 [0.570, 0.636] | 0.504 [0.466, 0.558] | 0.573 [0.545, 0.600] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7317 | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.7698 | 0.594 [0.570, 0.619] | 0.489 [0.459, 0.540] | 0.574 [0.552, 0.597] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.7553 | 0.592 [0.559, 0.624] | 0.509 [0.472, 0.572] | 0.594 [0.563, 0.625] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.7355 | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] | 0.553 [0.533, 0.573] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.7317 | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.7536 | 0.575 [0.561, 0.594] | 0.525 [0.486, 0.572] | 0.568 [0.544, 0.593] |
| 3 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.7345 | 0.555 [0.516, 0.596] | 0.525 [0.488, 0.574] | 0.599 [0.567, 0.632] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.7718 | 0.551 [0.518, 0.586] | 0.523 [0.479, 0.582] | 0.566 [0.538, 0.595] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.7528 | 0.551 [0.512, 0.588] | 0.522 [0.478, 0.578] | 0.566 [0.538, 0.595] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-baco).

## Leafroll, Chardonnay

Chance: BA 0.500, AUPRC 0.488. References: logistic regression (204 bands) BA 0.533 [0.473, 0.593], AUPRC 0.482 [0.443, 0.546]; logistic regression (RGB) BA 0.491 [0.431, 0.551], AUPRC 0.498 [0.445, 0.562].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.6467 | 0.554 [0.534, 0.578] | 0.582 [0.544, 0.627] | 0.543 [0.516, 0.570] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6497 | 0.526 [0.490, 0.558] | 0.556 [0.514, 0.606] | 0.527 [0.496, 0.558] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6499 | 0.537 [0.506, 0.573] | 0.596 [0.559, 0.637] | 0.574 [0.541, 0.606] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6508 | 0.541 [0.513, 0.569] | 0.587 [0.548, 0.628] | 0.548 [0.519, 0.576] |
| 5 | [CNN, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay/final_report.md) | 5 seeds × 5 folds | 0.6544 | 0.553 [0.521, 0.585] | 0.582 [0.546, 0.626] | 0.545 [0.521, 0.570] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6553 | 0.564 [0.533, 0.596] | 0.571 [0.537, 0.612] | 0.550 [0.524, 0.573] |
| 7 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6579 | 0.566 [0.527, 0.602] | 0.557 [0.516, 0.624] | 0.555 [0.519, 0.590] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6583 | 0.564 [0.536, 0.592] | 0.605 [0.571, 0.646] | 0.568 [0.538, 0.597] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6586 | 0.565 [0.534, 0.597] | 0.575 [0.544, 0.615] | 0.551 [0.523, 0.579] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6591 | 0.545 [0.510, 0.581] | 0.577 [0.536, 0.623] | 0.551 [0.515, 0.586] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6887 | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.549 [0.527, 0.571] |
| 2 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6606 | 0.580 [0.548, 0.609] | 0.575 [0.541, 0.615] | 0.558 [0.527, 0.587] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6970 | 0.576 [0.547, 0.604] | 0.577 [0.549, 0.614] | 0.578 [0.551, 0.605] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.6893 | 0.576 [0.543, 0.607] | 0.589 [0.547, 0.646] | 0.575 [0.543, 0.608] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6627 | 0.573 [0.545, 0.604] | 0.591 [0.549, 0.641] | 0.574 [0.542, 0.608] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6583 | 0.564 [0.536, 0.592] | 0.605 [0.571, 0.646] | 0.568 [0.538, 0.597] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6887 | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.549 [0.527, 0.571] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.6760 | 0.567 [0.538, 0.595] | 0.600 [0.567, 0.639] | 0.570 [0.541, 0.600] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.6816 | 0.553 [0.525, 0.584] | 0.600 [0.556, 0.650] | 0.566 [0.537, 0.594] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6674 | 0.545 [0.512, 0.577] | 0.597 [0.552, 0.646] | 0.561 [0.530, 0.592] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-chardonnay).

## Leafroll, Vidal

Chance: BA 0.500, AUPRC 0.104. References: logistic regression (204 bands) BA 0.457 [0.370, 0.543], AUPRC 0.115 [0.079, 0.223]; logistic regression (RGB) BA 0.422 [0.336, 0.510], AUPRC 0.100 [0.077, 0.176].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25/final_report.md) | 5 seeds × 5 folds | 1.0732 | 0.387 [0.320, 0.459] | 0.083 [0.080, 0.098] | 0.379 [0.334, 0.430] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.0785 | 0.418 [0.353, 0.490] | 0.085 [0.080, 0.106] | 0.384 [0.322, 0.453] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0828 | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0896 | 0.465 [0.417, 0.512] | 0.102 [0.095, 0.132] | 0.459 [0.415, 0.503] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.0935 | 0.429 [0.362, 0.507] | 0.105 [0.096, 0.134] | 0.449 [0.389, 0.513] |
| 6 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 1.0962 | 0.478 [0.420, 0.543] | 0.106 [0.089, 0.171] | 0.430 [0.365, 0.496] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1017 | 0.433 [0.369, 0.496] | 0.093 [0.085, 0.141] | 0.426 [0.383, 0.473] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1026 | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 9 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 1.1073 | 0.453 [0.381, 0.518] | 0.092 [0.082, 0.122] | 0.428 [0.357, 0.500] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1119 | 0.428 [0.357, 0.497] | 0.084 [0.079, 0.105] | 0.381 [0.321, 0.444] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 1.1954 | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] | 0.476 [0.394, 0.569] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1026 | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 3 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 1.1991 | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 1.0828 | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1215 | 0.492 [0.419, 0.569] | 0.106 [0.092, 0.164] | 0.469 [0.399, 0.547] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 1.1991 | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 1.1026 | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 1.1433 | 0.417 [0.349, 0.484] | 0.108 [0.088, 0.178] | 0.457 [0.382, 0.533] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 1.1152 | 0.457 [0.396, 0.520] | 0.107 [0.091, 0.160] | 0.474 [0.407, 0.543] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003/final_report.md) | 5 seeds × 5 folds | 1.1267 | 0.444 [0.394, 0.479] | 0.106 [0.097, 0.136] | 0.452 [0.404, 0.497] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-vidal).

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)

Chance: BA 0.500, AUPRC 0.341. References: logistic regression (204 bands) BA 0.587 [0.557, 0.616], AUPRC 0.397 [0.374, 0.431]; logistic regression (RGB) BA 0.573 [0.546, 0.599], AUPRC 0.427 [0.401, 0.464]; variety-only rule BA 0.676 [0.676, 0.676], AUPRC 0.418 [0.418, 0.418].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7728 | 0.607 [0.592, 0.621] | 0.493 [0.469, 0.526] | 0.679 [0.667, 0.691] |
| 2 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7736 | 0.651 [0.634, 0.667] | 0.467 [0.442, 0.499] | 0.670 [0.654, 0.686] |
| 3 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7737 | 0.632 [0.618, 0.646] | 0.503 [0.479, 0.530] | 0.671 [0.656, 0.684] |
| 4 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3 | 0.7738 | 0.612 [0.601, 0.622] | 0.500 [0.477, 0.525] | 0.679 [0.668, 0.691] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7766 | 0.634 [0.621, 0.648] | 0.508 [0.485, 0.534] | 0.691 [0.678, 0.703] |
| 6 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7778 | 0.624 [0.611, 0.636] | 0.515 [0.488, 0.542] | 0.672 [0.659, 0.685] |
| 7 | [six-head CNN, SGD, OSNMF-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on folds 2, 3; seeds 0–4 on folds 1, 4, 5 | 0.7780 | 0.631 [0.621, 0.641] | 0.510 [0.487, 0.539] | 0.698 [0.687, 0.709] |
| 8 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7781 | 0.634 [0.623, 0.644] | 0.496 [0.477, 0.518] | 0.674 [0.662, 0.685] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.7788 | 0.616 [0.600, 0.631] | 0.488 [0.468, 0.514] | 0.675 [0.661, 0.689] |
| 10 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.7791 | 0.630 [0.614, 0.645] | 0.501 [0.478, 0.529] | 0.683 [0.670, 0.696] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.8481 | 0.687 [0.675, 0.699] | 0.513 [0.495, 0.536] | 0.721 [0.707, 0.735] |
| 2 | [six-head CNN, SGD, MGDA-LGN · 204 bands · SGD lr 0.03, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.03_wd0.005/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.8141 | 0.681 [0.664, 0.696] | 0.482 [0.462, 0.510] | 0.691 [0.675, 0.706] |
| 3 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.8009 | 0.680 [0.666, 0.694] | 0.506 [0.478, 0.540] | 0.713 [0.699, 0.726] |
| 4 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.8005 | 0.679 [0.664, 0.695] | 0.511 [0.488, 0.539] | 0.712 [0.698, 0.725] |
| 5 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001/final_report.md) | seed 0 on all 5 folds | 0.8223 | 0.678 [0.657, 0.699] | 0.488 [0.463, 0.522] | 0.699 [0.681, 0.717] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.7953 | 0.654 [0.635, 0.673] | 0.545 [0.521, 0.573] | 0.717 [0.701, 0.732] |
| 2 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.1, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1/final_report.md) | seed 0 on all 5 folds | 0.7950 | 0.643 [0.624, 0.660] | 0.533 [0.513, 0.560] | 0.734 [0.719, 0.749] |
| 3 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.7897 | 0.659 [0.636, 0.682] | 0.528 [0.502, 0.559] | 0.710 [0.692, 0.727] |
| 4 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7906 | 0.663 [0.646, 0.681] | 0.528 [0.502, 0.560] | 0.714 [0.700, 0.728] |
| 5 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7923 | 0.625 [0.612, 0.637] | 0.528 [0.499, 0.558] | 0.705 [0.691, 0.718] |

All 804 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc).

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)

Chance: BA 0.500, AUPRC 0.257. References: logistic regression (204 bands) BA 0.711 [0.691, 0.731], AUPRC 0.377 [0.361, 0.402]; logistic regression (RGB) BA 0.637 [0.613, 0.662], AUPRC 0.365 [0.339, 0.402]; variety-only rule BA 0.766 [0.766, 0.766], AUPRC 0.416 [0.416, 0.416].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7728 | 0.588 [0.573, 0.603] | 0.317 [0.303, 0.337] | 0.637 [0.621, 0.654] |
| 2 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7736 | 0.685 [0.669, 0.700] | 0.356 [0.345, 0.372] | 0.702 [0.690, 0.714] |
| 3 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7737 | 0.687 [0.672, 0.699] | 0.470 [0.444, 0.500] | 0.713 [0.699, 0.727] |
| 4 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3 | 0.7738 | 0.688 [0.679, 0.697] | 0.489 [0.467, 0.516] | 0.760 [0.751, 0.770] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.7766 | 0.677 [0.664, 0.690] | 0.384 [0.371, 0.403] | 0.716 [0.705, 0.728] |
| 6 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7778 | 0.673 [0.661, 0.684] | 0.492 [0.468, 0.519] | 0.736 [0.726, 0.747] |
| 7 | [six-head CNN, SGD, OSNMF-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on folds 2, 3; seeds 0–4 on folds 1, 4, 5 | 0.7780 | 0.711 [0.702, 0.720] | 0.498 [0.478, 0.526] | 0.773 [0.764, 0.782] |
| 8 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.01/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7781 | 0.694 [0.684, 0.703] | 0.488 [0.469, 0.511] | 0.767 [0.757, 0.775] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.7788 | 0.672 [0.657, 0.688] | 0.438 [0.416, 0.463] | 0.727 [0.714, 0.738] |
| 10 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.7791 | 0.686 [0.672, 0.700] | 0.476 [0.453, 0.505] | 0.739 [0.727, 0.750] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4; seeds 0–4 on folds 1, 5 | 0.8493 | 0.752 [0.739, 0.764] | 0.452 [0.433, 0.477] | 0.763 [0.752, 0.773] |
| 2 | [six-head CNN, SGD, SVD-PGA · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.03/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.7988 | 0.750 [0.734, 0.766] | 0.493 [0.471, 0.520] | 0.773 [0.763, 0.782] |
| 3 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.8009 | 0.748 [0.734, 0.760] | 0.493 [0.468, 0.526] | 0.778 [0.768, 0.787] |
| 4 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.8109 | 0.747 [0.732, 0.763] | 0.483 [0.464, 0.508] | 0.769 [0.757, 0.781] |
| 5 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.01_wd5e-05/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.8073 | 0.747 [0.731, 0.763] | 0.489 [0.464, 0.516] | 0.762 [0.750, 0.773] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LN · 204 bands · SGD lr 0.03, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.7953 | 0.692 [0.673, 0.711] | 0.520 [0.495, 0.550] | 0.769 [0.755, 0.783] |
| 2 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.7923 | 0.699 [0.687, 0.711] | 0.516 [0.488, 0.546] | 0.776 [0.764, 0.787] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.8051 | 0.723 [0.710, 0.735] | 0.516 [0.495, 0.540] | 0.779 [0.769, 0.790] |
| 4 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.8007 | 0.713 [0.696, 0.731] | 0.514 [0.490, 0.544] | 0.780 [0.768, 0.792] |
| 5 | [six-head CNN, SGD, MGDA-GN · 204 bands · SGD lr 0.1, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1/final_report.md) | seed 0 on all 5 folds | 0.7950 | 0.694 [0.676, 0.711] | 0.513 [0.492, 0.541] | 0.786 [0.771, 0.800] |

All 748 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only).

## Red blotch, Baco

Chance: BA 0.500, AUPRC 0.544. References: logistic regression (204 bands) BA 0.548 [0.489, 0.601], AUPRC 0.547 [0.501, 0.613]; logistic regression (RGB) BA 0.559 [0.507, 0.614], AUPRC 0.548 [0.506, 0.611].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.5916 | 0.518 [0.474, 0.566] | 0.594 [0.547, 0.661] | 0.535 [0.482, 0.591] |
| 2 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5961 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 3 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.5983 | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] |
| 4 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.5998 | 0.526 [0.482, 0.574] | 0.590 [0.544, 0.656] | 0.529 [0.478, 0.586] |
| 5 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.6003 | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] |
| 6 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6018 | 0.513 [0.468, 0.560] | 0.596 [0.551, 0.655] | 0.531 [0.483, 0.583] |
| 7 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6033 | 0.512 [0.466, 0.561] | 0.592 [0.547, 0.657] | 0.537 [0.481, 0.595] |
| 8 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6037 | 0.521 [0.474, 0.567] | 0.585 [0.537, 0.657] | 0.513 [0.458, 0.572] |
| 9 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6050 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |
| 10 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6070 | 0.496 [0.443, 0.547] | 0.572 [0.529, 0.636] | 0.507 [0.455, 0.561] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5961 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.6148 | 0.541 [0.490, 0.594] | 0.549 [0.508, 0.608] | 0.507 [0.446, 0.570] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.6112 | 0.540 [0.488, 0.592] | 0.552 [0.510, 0.610] | 0.510 [0.448, 0.574] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6141 | 0.539 [0.493, 0.586] | 0.566 [0.527, 0.628] | 0.514 [0.464, 0.565] |
| 5 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6050 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5961 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 2 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.6003 | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] |
| 3 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6050 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |
| 4 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.5983 | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6124 | 0.483 [0.437, 0.533] | 0.599 [0.549, 0.658] | 0.519 [0.469, 0.569] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-baco).

## Red blotch, Chardonnay

Chance: BA 0.500, AUPRC 0.352. References: logistic regression (204 bands) BA 0.597 [0.537, 0.656], AUPRC 0.467 [0.396, 0.550]; logistic regression (RGB) BA 0.634 [0.575, 0.694], AUPRC 0.484 [0.419, 0.566].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.8130 | 0.589 [0.535, 0.641] | 0.496 [0.427, 0.572] | 0.576 [0.522, 0.627] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8139 | 0.548 [0.493, 0.602] | 0.472 [0.403, 0.550] | 0.542 [0.480, 0.600] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8143 | 0.575 [0.518, 0.628] | 0.493 [0.421, 0.574] | 0.560 [0.498, 0.618] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8144 | 0.553 [0.498, 0.605] | 0.489 [0.419, 0.569] | 0.561 [0.499, 0.617] |
| 5 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.8152 | 0.554 [0.504, 0.605] | 0.461 [0.397, 0.538] | 0.541 [0.481, 0.597] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8158 | 0.570 [0.517, 0.624] | 0.481 [0.411, 0.562] | 0.540 [0.475, 0.602] |
| 7 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.8182 | 0.572 [0.517, 0.624] | 0.483 [0.414, 0.561] | 0.559 [0.502, 0.613] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.8183 | 0.604 [0.552, 0.654] | 0.502 [0.432, 0.583] | 0.568 [0.510, 0.624] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8187 | 0.537 [0.483, 0.593] | 0.472 [0.402, 0.552] | 0.546 [0.486, 0.605] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.8201 | 0.541 [0.485, 0.597] | 0.459 [0.394, 0.539] | 0.551 [0.490, 0.608] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.8357 | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] | 0.617 [0.555, 0.674] |
| 2 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8374 | 0.626 [0.578, 0.673] | 0.490 [0.427, 0.575] | 0.609 [0.555, 0.658] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.8414 | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.579 [0.522, 0.634] |
| 4 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.8540 | 0.611 [0.555, 0.667] | 0.479 [0.409, 0.563] | 0.599 [0.532, 0.661] |
| 5 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8279 | 0.611 [0.560, 0.663] | 0.476 [0.412, 0.554] | 0.597 [0.543, 0.648] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.8356 | 0.602 [0.548, 0.655] | 0.522 [0.452, 0.600] | 0.584 [0.527, 0.636] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.8414 | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.579 [0.522, 0.634] |
| 3 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | 5 seeds × 5 folds | 0.8480 | 0.610 [0.551, 0.666] | 0.516 [0.440, 0.602] | 0.634 [0.568, 0.696] |
| 4 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.8357 | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] | 0.617 [0.555, 0.674] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.8320 | 0.607 [0.557, 0.654] | 0.514 [0.446, 0.588] | 0.577 [0.525, 0.628] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-chardonnay).

## Red blotch, Vidal

Chance: BA 0.500, AUPRC 0.692. References: logistic regression (204 bands) BA 0.538 [0.476, 0.601], AUPRC 0.745 [0.702, 0.790]; logistic regression (RGB) BA 0.528 [0.461, 0.589], AUPRC 0.793 [0.750, 0.833].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3836 | 0.515 [0.464, 0.560] | 0.718 [0.689, 0.759] | 0.530 [0.482, 0.576] |
| 2 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3855 | 0.510 [0.466, 0.554] | 0.719 [0.681, 0.770] | 0.535 [0.483, 0.583] |
| 3 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3879 | 0.505 [0.450, 0.558] | 0.747 [0.709, 0.786] | 0.532 [0.474, 0.590] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3885 | 0.498 [0.448, 0.545] | 0.715 [0.687, 0.754] | 0.524 [0.478, 0.569] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3919 | 0.546 [0.490, 0.600] | 0.752 [0.708, 0.802] | 0.577 [0.517, 0.635] |
| 6 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3921 | 0.500 [0.454, 0.546] | 0.742 [0.702, 0.781] | 0.524 [0.466, 0.576] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3925 | 0.508 [0.455, 0.559] | 0.730 [0.695, 0.780] | 0.543 [0.488, 0.594] |
| 8 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.3934 | 0.521 [0.470, 0.571] | 0.740 [0.700, 0.778] | 0.508 [0.448, 0.563] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3942 | 0.524 [0.471, 0.575] | 0.726 [0.690, 0.775] | 0.555 [0.498, 0.612] |
| 10 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.3943 | 0.504 [0.453, 0.555] | 0.746 [0.709, 0.786] | 0.544 [0.486, 0.599] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.3948 | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3980 | 0.570 [0.513, 0.625] | 0.753 [0.711, 0.808] | 0.598 [0.540, 0.655] |
| 3 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.3984 | 0.561 [0.509, 0.612] | 0.768 [0.728, 0.814] | 0.587 [0.532, 0.644] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4039 | 0.549 [0.503, 0.594] | 0.739 [0.702, 0.787] | 0.574 [0.521, 0.623] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.4017 | 0.548 [0.495, 0.598] | 0.732 [0.697, 0.780] | 0.552 [0.500, 0.606] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.3984 | 0.561 [0.509, 0.612] | 0.768 [0.728, 0.814] | 0.587 [0.532, 0.644] |
| 2 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.3958 | 0.533 [0.485, 0.584] | 0.762 [0.726, 0.800] | 0.561 [0.506, 0.615] |
| 3 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.3948 | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.4021 | 0.542 [0.494, 0.590] | 0.760 [0.713, 0.809] | 0.590 [0.534, 0.641] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.3980 | 0.570 [0.513, 0.625] | 0.753 [0.711, 0.808] | 0.598 [0.540, 0.655] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-vidal).

## Red blotch, pooled, all 998 leaves

Chance: BA 0.500, AUPRC 0.638. References: logistic regression (204 bands) BA 0.663 [0.643, 0.684], AUPRC 0.808 [0.792, 0.825]; logistic regression (RGB) BA 0.641 [0.619, 0.664], AUPRC 0.792 [0.775, 0.811]; variety-only rule BA 0.706 [0.706, 0.706], AUPRC 0.853 [0.853, 0.853].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.3999 | 0.676 [0.666, 0.686] | 0.843 [0.838, 0.850] | 0.748 [0.739, 0.756] |
| 2 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5 | 0.3999 | 0.681 [0.667, 0.695] | 0.842 [0.834, 0.850] | 0.753 [0.741, 0.763] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4002 | 0.702 [0.688, 0.716] | 0.840 [0.830, 0.850] | 0.755 [0.743, 0.766] |
| 4 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4003 | 0.686 [0.671, 0.700] | 0.848 [0.840, 0.855] | 0.748 [0.739, 0.757] |
| 5 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4004 | 0.702 [0.688, 0.716] | 0.851 [0.842, 0.860] | 0.756 [0.746, 0.766] |
| 6 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.4005 | 0.665 [0.649, 0.680] | 0.848 [0.838, 0.857] | 0.747 [0.735, 0.758] |
| 7 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.4007 | 0.676 [0.664, 0.687] | 0.847 [0.839, 0.854] | 0.748 [0.738, 0.757] |
| 8 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4009 | 0.689 [0.676, 0.701] | 0.849 [0.841, 0.856] | 0.756 [0.746, 0.766] |
| 9 | [six-head CNN, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.0003/final_report.md) | seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4 | 0.4010 | 0.685 [0.671, 0.699] | 0.841 [0.829, 0.853] | 0.758 [0.747, 0.769] |
| 10 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4011 | 0.703 [0.690, 0.717] | 0.856 [0.849, 0.863] | 0.768 [0.758, 0.778] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4118 | 0.715 [0.698, 0.731] | 0.843 [0.832, 0.854] | 0.771 [0.758, 0.784] |
| 2 | [six-head CNN, SGD, MGDA-LGN · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4107 | 0.714 [0.702, 0.726] | 0.862 [0.855, 0.870] | 0.774 [0.765, 0.784] |
| 3 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.4101 | 0.712 [0.696, 0.726] | 0.859 [0.850, 0.868] | 0.766 [0.756, 0.777] |
| 4 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4129 | 0.710 [0.697, 0.722] | 0.853 [0.844, 0.862] | 0.758 [0.747, 0.768] |
| 5 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.4130 | 0.710 [0.697, 0.722] | 0.843 [0.834, 0.853] | 0.752 [0.741, 0.764] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4134 | 0.704 [0.694, 0.715] | 0.863 [0.856, 0.870] | 0.775 [0.766, 0.783] |
| 2 | [six-head small ResNet, SGD, SVD-PGA · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4100 | 0.697 [0.682, 0.713] | 0.862 [0.855, 0.870] | 0.772 [0.762, 0.782] |
| 3 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4151 | 0.701 [0.688, 0.714] | 0.862 [0.857, 0.867] | 0.772 [0.764, 0.780] |
| 4 | [six-head CNN, SGD, MGDA-LGN · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4107 | 0.714 [0.702, 0.726] | 0.862 [0.855, 0.870] | 0.774 [0.765, 0.784] |
| 5 | [six-head small ResNet, SGD, MGDA-GN · 204 bands · SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4135 | 0.696 [0.684, 0.709] | 0.861 [0.854, 0.868] | 0.771 [0.761, 0.781] |

All 821 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-all-998-leaves).

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

Chance: BA 0.500, AUPRC 0.529. References: logistic regression (204 bands) BA 0.580 [0.557, 0.605], AUPRC 0.646 [0.618, 0.679]; logistic regression (RGB) BA 0.610 [0.588, 0.633], AUPRC 0.663 [0.635, 0.692]; variety-only rule BA 0.619 [0.619, 0.619], AUPRC 0.650 [0.650, 0.650].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.5943 | 0.615 [0.592, 0.637] | 0.648 [0.623, 0.678] | 0.652 [0.630, 0.674] |
| 2 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.5976 | 0.616 [0.593, 0.638] | 0.658 [0.632, 0.688] | 0.652 [0.629, 0.675] |
| 3 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.5976 | 0.617 [0.592, 0.643] | 0.654 [0.629, 0.680] | 0.651 [0.629, 0.672] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5978 | 0.614 [0.593, 0.636] | 0.659 [0.632, 0.692] | 0.651 [0.629, 0.673] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.5980 | 0.602 [0.578, 0.625] | 0.634 [0.610, 0.661] | 0.633 [0.611, 0.654] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.5986 | 0.618 [0.596, 0.639] | 0.657 [0.629, 0.685] | 0.646 [0.624, 0.666] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.5989 | 0.592 [0.568, 0.615] | 0.639 [0.614, 0.669] | 0.627 [0.604, 0.650] |
| 8 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.6006 | 0.609 [0.587, 0.630] | 0.659 [0.632, 0.688] | 0.648 [0.626, 0.671] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.6013 | 0.607 [0.586, 0.628] | 0.625 [0.602, 0.654] | 0.635 [0.613, 0.657] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal/final_report.md) | 5 seeds × 5 folds | 0.6013 | 0.604 [0.582, 0.626] | 0.654 [0.628, 0.682] | 0.642 [0.620, 0.663] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.6047 | 0.625 [0.605, 0.643] | 0.639 [0.615, 0.666] | 0.647 [0.627, 0.668] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.6056 | 0.623 [0.603, 0.641] | 0.644 [0.619, 0.673] | 0.640 [0.618, 0.663] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6102 | 0.620 [0.598, 0.641] | 0.652 [0.626, 0.684] | 0.652 [0.628, 0.674] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.6038 | 0.619 [0.598, 0.640] | 0.641 [0.616, 0.670] | 0.646 [0.626, 0.667] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6021 | 0.618 [0.595, 0.640] | 0.656 [0.629, 0.687] | 0.650 [0.629, 0.673] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.5978 | 0.614 [0.593, 0.636] | 0.659 [0.632, 0.692] | 0.651 [0.629, 0.673] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.6070 | 0.616 [0.590, 0.640] | 0.659 [0.632, 0.688] | 0.651 [0.627, 0.674] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.6006 | 0.609 [0.587, 0.630] | 0.659 [0.632, 0.688] | 0.648 [0.626, 0.671] |
| 4 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.5976 | 0.616 [0.593, 0.638] | 0.658 [0.632, 0.688] | 0.652 [0.629, 0.675] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.6056 | 0.601 [0.575, 0.627] | 0.658 [0.631, 0.687] | 0.647 [0.624, 0.671] |

All 46 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal).

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

Chance: BA 0.500, AUPRC 0.529. References: logistic regression (204 bands) BA 0.590 [0.566, 0.615], AUPRC 0.640 [0.616, 0.670]; logistic regression (RGB) BA 0.585 [0.559, 0.611], AUPRC 0.637 [0.607, 0.670]; variety-only rule BA 0.609 [0.609, 0.609], AUPRC 0.647 [0.647, 0.647].

Top 10 by mean validation loss (seed 0, mean over the 5 folds; lower is better; #1 is the model reported for this task):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.3999 | 0.573 [0.561, 0.586] | 0.646 [0.629, 0.667] | 0.627 [0.614, 0.640] |
| 2 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.0003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5 | 0.3999 | 0.593 [0.575, 0.612] | 0.657 [0.639, 0.677] | 0.642 [0.626, 0.659] |
| 3 | [six-head small ResNet, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4002 | 0.603 [0.585, 0.620] | 0.637 [0.615, 0.663] | 0.643 [0.626, 0.659] |
| 4 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.4003 | 0.582 [0.563, 0.599] | 0.634 [0.614, 0.657] | 0.626 [0.612, 0.641] |
| 5 | [six-head CNN, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4 | 0.4004 | 0.602 [0.585, 0.619] | 0.626 [0.608, 0.651] | 0.639 [0.624, 0.654] |
| 6 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.4005 | 0.591 [0.573, 0.608] | 0.632 [0.608, 0.661] | 0.633 [0.616, 0.649] |
| 7 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw/final_report.md) | 5 seeds × 5 folds | 0.4007 | 0.568 [0.553, 0.581] | 0.631 [0.613, 0.652] | 0.625 [0.611, 0.638] |
| 8 | [six-head small ResNet, SGD, LS · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4009 | 0.601 [0.585, 0.616] | 0.637 [0.614, 0.662] | 0.642 [0.626, 0.657] |
| 9 | [six-head CNN, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.0003/final_report.md) | seed 0 on folds 2, 5; seeds 0–4 on folds 1, 3, 4 | 0.4010 | 0.581 [0.564, 0.598] | 0.645 [0.626, 0.667] | 0.652 [0.636, 0.668] |
| 10 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4011 | 0.598 [0.581, 0.615] | 0.662 [0.644, 0.685] | 0.661 [0.646, 0.676] |

Highest test scores (optimistic, chosen on the test rows), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4118 | 0.632 [0.610, 0.652] | 0.675 [0.654, 0.700] | 0.680 [0.662, 0.697] |
| 2 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.4050 | 0.630 [0.611, 0.648] | 0.648 [0.628, 0.675] | 0.651 [0.633, 0.668] |
| 3 | [six-head CNN, SGD, MGDA · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4140 | 0.629 [0.613, 0.645] | 0.651 [0.631, 0.674] | 0.646 [0.630, 0.662] |
| 4 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001/final_report.md) | seed 0 on all 5 folds | 0.4133 | 0.628 [0.608, 0.648] | 0.669 [0.647, 0.697] | 0.671 [0.654, 0.688] |
| 5 | [six-head CNN, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.03/final_report.md) | seed 0 on all 5 folds | 0.4023 | 0.628 [0.613, 0.643] | 0.662 [0.647, 0.680] | 0.659 [0.646, 0.672] |

Top 5 by AUPRC (optimistic):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.03, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.03_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.4104 | 0.616 [0.596, 0.634] | 0.681 [0.658, 0.710] | 0.666 [0.648, 0.683] |
| 2 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.4194 | 0.602 [0.588, 0.617] | 0.679 [0.659, 0.703] | 0.665 [0.652, 0.680] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.4222 | 0.607 [0.585, 0.629] | 0.677 [0.656, 0.700] | 0.662 [0.642, 0.683] |
| 4 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 3, 5; seeds 0–4 on folds 1, 2, 4 | 0.4094 | 0.605 [0.584, 0.626] | 0.675 [0.653, 0.700] | 0.665 [0.647, 0.682] |
| 5 | [six-head small ResNet, SGD, MGDA-LGN · 204 bands · SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.4118 | 0.632 [0.610, 0.652] | 0.675 [0.654, 0.700] | 0.680 [0.662, 0.697] |

All 821 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998).
