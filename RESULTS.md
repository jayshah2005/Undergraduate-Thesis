# Results: how high can balanced accuracy and AUPRC go?

Built by `report_runs.py` from the saved predictions of 874 trained models (every CNN, single-task and six-head, every tuning-grid setting, 204 bands and RGB). The planned comparisons, with their ✓/✗ marks, are on [COMPARISONS.md](COMPARISONS.md); every model ranked is on [ALL_RUNS.md](ALL_RUNS.md); each run folder has its own `final_report.md` and `metrics.md`.

**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each). **Balanced accuracy (BA)**: the mean of the share of diseased leaves found and the share of healthy leaves found, calling a leaf diseased at P ≥ 0.5; chance 0.5 (variety: the mean share of each variety found, chance 0.25). **AUPRC**: area under the precision-recall curve (average precision); chance is the share of diseased leaves, so it differs per task (given in the table). Brackets: 95% interval from 2000 resamples of leaves within each field row × class.

**Read the best scores as optimistic.** "Highest" is the best test score among hundreds of models, so it is partly luck: picking the maximum of many noisy scores overstates how well that model would do on new leaves. The honest counterpart is the last column: each test row takes the model with the lowest validation loss on its own validation row (the test row chooses nothing), from every model of that task whose loss is comparable (variety: the variety CNNs; disease: the single-task CNNs and the six-head disease head). The **variety-only rule** guesses a leaf's disease from its variety's disease rate alone; a pooled model must beat it to show it sees the disease rather than the variety.

## Best score per task

BA · AUPRC unless marked. Leafroll's planned rows leave out Cab Franc (1 leaf with leafroll in 250). The row "Cab Franc included" was added on request: only the six-head models predicted Cab Franc leaves (their leafroll head never trained on them), and since Cab Franc is almost all negative, recognising it raises every score, the rule's too.

| task | chance | variety-only rule | logistic regression (204 bands) | highest BA [95% CI] (model) | highest AUPRC [95% CI] (model) | chosen on validation |
|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | **0.937 [0.922, 0.951]** [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | **0.983 [0.978, 0.987]** [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | 0.952 · 0.989 |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | **0.603 [0.570, 0.636]** [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | **0.532 [0.491, 0.597]** [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 0.581 · 0.520 |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | **0.586 [0.566, 0.606]** [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | **0.605 [0.571, 0.646]** [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 0.551 · 0.558 |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | **0.514 [0.441, 0.595]** [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | **0.126 [0.094, 0.218]** [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 0.418 · 0.085 |
| [Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)](#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc) | 0.500 · 0.341 | 0.676 · 0.418 | 0.587 · 0.397 | **0.680 [0.666, 0.694]** [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | **0.528 [0.502, 0.559]** [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | 0.639 · 0.519 |
| [Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)](#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | **0.748 [0.734, 0.760]** [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | **0.512 [0.484, 0.548]** [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003/final_report.md) | 0.687 · 0.505 |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | **0.550 [0.497, 0.604]** [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | **0.624 [0.575, 0.690]** [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 0.547 · 0.569 |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | **0.628 [0.576, 0.679]** [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | **0.522 [0.452, 0.600]** [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1/final_report.md) | 0.578 · 0.522 |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | **0.573 [0.518, 0.628]** [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | **0.768 [0.728, 0.814]** [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 0.576 · 0.761 |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | **0.712 [0.696, 0.726]** [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | **0.863 [0.856, 0.870]** [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005/final_report.md) | 0.694 · 0.852 |
| [Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)](#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal) | 0.500 · 0.529 | 0.619 · 0.650 | 0.580 · 0.646 | **0.625 [0.605, 0.643]** [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_eca/final_report.md) | **0.659 [0.632, 0.692]** [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_small_resnet/final_report.md) | 0.614 · 0.660 |
| [Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)](#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998) | 0.500 · 0.529 | 0.609 · 0.647 | 0.590 · 0.640 | **0.630 [0.611, 0.648]** [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | **0.679 [0.659, 0.703]** [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | 0.612 · 0.648 |

Which model each test row chose on validation:

| task | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Leafroll, Baco | small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Leafroll, Chardonnay | CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Leafroll, Vidal | CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25 | CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5 | CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25 | small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5 | CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5 |
| Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) | six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | six-head CNN, AdamW, MGDA-LN · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25 | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5 | six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25 |
| Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) | six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | six-head CNN, AdamW, MGDA-LN · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25 | six-head CNN, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25 |
| Red blotch, Baco | CNN, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Red blotch, Chardonnay | CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25 |
| Red blotch, Vidal | small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25 | small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Red blotch, pooled, all 998 leaves | CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | six-head small ResNet, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | six-head small ResNet, AdamW, MGDA · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25 |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25 | CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25 | small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25 | CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5 |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5 | six-head small ResNet, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | six-head small ResNet, AdamW, MGDA · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25 |

## Variety (4 classes), all 998 leaves

Chance: BA 0.250, AUPRC 0.250. References: logistic regression (204 bands) BA 0.885 [0.870, 0.900], AUPRC 0.963 [0.954, 0.971]; logistic regression (RGB) BA 0.675 [0.649, 0.702], AUPRC 0.693 [0.667, 0.724].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 3 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] | 0.989 [0.987, 0.991] |
| 5 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.923 [0.909, 0.937] | 0.958 [0.946, 0.970] | 0.981 [0.975, 0.986] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](variety_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.921 [0.911, 0.931] | 0.954 [0.947, 0.960] | 0.976 [0.973, 0.979] |
| 7 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| 8 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] | 0.988 [0.986, 0.990] |
| 9 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb/final_report.md) | 5 seeds × 5 folds | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] | 0.988 [0.985, 0.991] |
| 10 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] | 0.988 [0.985, 0.991] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.927 [0.917, 0.938] | 0.983 [0.978, 0.987] | 0.993 [0.991, 0.995] |
| 2 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 3 | [six-head small ResNet, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.896 [0.882, 0.909] | 0.979 [0.973, 0.984] | 0.991 [0.989, 0.994] |
| 4 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 5 | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] | 0.990 [0.989, 0.992] |
| 6 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| 7 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25/final_report.md) | seed 0 on all 5 folds | 0.910 [0.899, 0.921] | 0.976 [0.969, 0.982] | 0.990 [0.987, 0.992] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](variety_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.903 [0.891, 0.915] | 0.975 [0.969, 0.980] | 0.990 [0.988, 0.992] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] | 0.989 [0.987, 0.991] |
| 10 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](variety_classification/cnn/results/rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] | 0.989 [0.986, 0.992] |

All 351 models: [ALL_RUNS.md](ALL_RUNS.md#variety-4-classes-all-998-leaves).

## Leafroll, Baco

Chance: BA 0.500, AUPRC 0.431. References: logistic regression (204 bands) BA 0.438 [0.385, 0.493], AUPRC 0.424 [0.383, 0.491]; logistic regression (RGB) BA 0.427 [0.380, 0.474], AUPRC 0.406 [0.383, 0.452].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.603 [0.570, 0.636] | 0.504 [0.466, 0.558] | 0.573 [0.545, 0.600] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.594 [0.570, 0.619] | 0.489 [0.459, 0.540] | 0.574 [0.552, 0.597] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.592 [0.559, 0.624] | 0.509 [0.472, 0.572] | 0.594 [0.563, 0.625] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] | 0.553 [0.533, 0.573] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.590 [0.551, 0.629] | 0.507 [0.473, 0.566] | 0.599 [0.567, 0.633] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.590 [0.559, 0.621] | 0.513 [0.478, 0.575] | 0.589 [0.560, 0.619] |
| 8 | [small ResNet, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.585 [0.552, 0.615] | 0.476 [0.454, 0.516] | 0.568 [0.548, 0.589] |
| 9 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.584 [0.556, 0.612] | 0.487 [0.465, 0.532] | 0.558 [0.539, 0.577] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.580 [0.543, 0.621] | 0.498 [0.472, 0.546] | 0.586 [0.557, 0.619] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.601 [0.581, 0.621] | 0.532 [0.491, 0.597] | 0.588 [0.563, 0.615] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.575 [0.561, 0.594] | 0.525 [0.486, 0.572] | 0.568 [0.544, 0.593] |
| 3 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.555 [0.516, 0.596] | 0.525 [0.488, 0.574] | 0.599 [0.567, 0.632] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.551 [0.518, 0.586] | 0.523 [0.479, 0.582] | 0.566 [0.538, 0.595] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.551 [0.512, 0.588] | 0.522 [0.478, 0.578] | 0.566 [0.538, 0.595] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.559 [0.540, 0.579] | 0.515 [0.484, 0.556] | 0.569 [0.547, 0.594] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.590 [0.559, 0.621] | 0.513 [0.478, 0.575] | 0.589 [0.560, 0.619] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.553 [0.517, 0.587] | 0.512 [0.475, 0.553] | 0.567 [0.536, 0.598] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.546 [0.517, 0.574] | 0.509 [0.475, 0.561] | 0.575 [0.548, 0.602] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.592 [0.559, 0.624] | 0.509 [0.472, 0.572] | 0.594 [0.563, 0.625] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-baco).

## Leafroll, Chardonnay

Chance: BA 0.500, AUPRC 0.488. References: logistic regression (204 bands) BA 0.533 [0.473, 0.593], AUPRC 0.482 [0.443, 0.546]; logistic regression (RGB) BA 0.491 [0.431, 0.551], AUPRC 0.498 [0.445, 0.562].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.549 [0.527, 0.571] |
| 2 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.580 [0.548, 0.609] | 0.575 [0.541, 0.615] | 0.558 [0.527, 0.587] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.576 [0.547, 0.604] | 0.577 [0.549, 0.614] | 0.578 [0.551, 0.605] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.576 [0.543, 0.607] | 0.589 [0.547, 0.646] | 0.575 [0.543, 0.608] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.573 [0.545, 0.604] | 0.591 [0.549, 0.641] | 0.574 [0.542, 0.608] |
| 6 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | 5 seeds × 5 folds | 0.573 [0.528, 0.617] | 0.540 [0.499, 0.603] | 0.569 [0.524, 0.612] |
| 7 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.573 [0.542, 0.601] | 0.578 [0.546, 0.617] | 0.562 [0.538, 0.588] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.572 [0.544, 0.600] | 0.575 [0.541, 0.616] | 0.549 [0.521, 0.576] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.570 [0.546, 0.594] | 0.565 [0.529, 0.614] | 0.544 [0.516, 0.571] |
| 10 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.570 [0.530, 0.606] | 0.586 [0.539, 0.648] | 0.611 [0.568, 0.655] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.564 [0.536, 0.592] | 0.605 [0.571, 0.646] | 0.568 [0.538, 0.597] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.586 [0.566, 0.606] | 0.600 [0.568, 0.636] | 0.549 [0.527, 0.571] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.567 [0.538, 0.595] | 0.600 [0.567, 0.639] | 0.570 [0.541, 0.600] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.553 [0.525, 0.584] | 0.600 [0.556, 0.650] | 0.566 [0.537, 0.594] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.545 [0.512, 0.577] | 0.597 [0.552, 0.646] | 0.561 [0.530, 0.592] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.537 [0.506, 0.573] | 0.596 [0.559, 0.637] | 0.574 [0.541, 0.606] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.573 [0.545, 0.604] | 0.591 [0.549, 0.641] | 0.574 [0.542, 0.608] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25/final_report.md) | 5 seeds × 5 folds | 0.576 [0.543, 0.607] | 0.589 [0.547, 0.646] | 0.575 [0.543, 0.608] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.546 [0.518, 0.574] | 0.588 [0.545, 0.639] | 0.550 [0.518, 0.580] |
| 10 | [small ResNet + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.545 [0.516, 0.576] | 0.588 [0.550, 0.630] | 0.572 [0.541, 0.601] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-chardonnay).

## Leafroll, Vidal

Chance: BA 0.500, AUPRC 0.104. References: logistic regression (204 bands) BA 0.457 [0.370, 0.543], AUPRC 0.115 [0.079, 0.223]; logistic regression (RGB) BA 0.422 [0.336, 0.510], AUPRC 0.100 [0.077, 0.176].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] | 0.476 [0.394, 0.569] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 3 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.492 [0.419, 0.569] | 0.106 [0.092, 0.164] | 0.469 [0.399, 0.547] |
| 6 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.491 [0.478, 0.505] | 0.089 [0.087, 0.105] | 0.414 [0.381, 0.447] |
| 7 | [small ResNet, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.482 [0.412, 0.552] | 0.099 [0.091, 0.126] | 0.461 [0.394, 0.526] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.482 [0.411, 0.560] | 0.091 [0.084, 0.118] | 0.425 [0.365, 0.499] |
| 9 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.481 [0.414, 0.549] | 0.090 [0.084, 0.107] | 0.435 [0.375, 0.492] |
| 10 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb/final_report.md) | 5 seeds × 5 folds | 0.480 [0.420, 0.541] | 0.085 [0.082, 0.099] | 0.411 [0.368, 0.458] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] | 0.478 [0.394, 0.583] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.508 [0.440, 0.576] | 0.109 [0.090, 0.167] | 0.462 [0.391, 0.536] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.417 [0.349, 0.484] | 0.108 [0.088, 0.178] | 0.457 [0.382, 0.533] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.457 [0.396, 0.520] | 0.107 [0.091, 0.160] | 0.474 [0.407, 0.543] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.444 [0.394, 0.479] | 0.106 [0.097, 0.136] | 0.452 [0.404, 0.497] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.492 [0.419, 0.569] | 0.106 [0.092, 0.164] | 0.469 [0.399, 0.547] |
| 7 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.478 [0.420, 0.543] | 0.106 [0.089, 0.171] | 0.430 [0.365, 0.496] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.429 [0.362, 0.507] | 0.105 [0.096, 0.134] | 0.449 [0.389, 0.513] |
| 9 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] | 0.476 [0.394, 0.569] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.498 [0.428, 0.564] | 0.103 [0.088, 0.150] | 0.448 [0.370, 0.522] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-vidal).

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)

Chance: BA 0.500, AUPRC 0.341. References: logistic regression (204 bands) BA 0.587 [0.557, 0.616], AUPRC 0.397 [0.374, 0.431]; logistic regression (RGB) BA 0.573 [0.546, 0.599], AUPRC 0.427 [0.401, 0.464]; variety-only rule BA 0.676 [0.676, 0.676], AUPRC 0.418 [0.418, 0.418].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.680 [0.666, 0.694] | 0.506 [0.478, 0.540] | 0.713 [0.699, 0.726] |
| 2 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.674 [0.657, 0.690] | 0.513 [0.484, 0.548] | 0.700 [0.684, 0.716] |
| 3 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.668 [0.653, 0.683] | 0.472 [0.453, 0.494] | 0.675 [0.664, 0.686] |
| 4 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.666 [0.649, 0.683] | 0.525 [0.497, 0.563] | 0.709 [0.690, 0.727] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.666 [0.649, 0.684] | 0.478 [0.459, 0.504] | 0.691 [0.677, 0.705] |
| 6 | [six-head CNN, AdamW, MGDA-LN · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.664 [0.643, 0.685] | 0.494 [0.473, 0.519] | 0.694 [0.678, 0.710] |
| 7 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.662 [0.640, 0.683] | 0.510 [0.484, 0.542] | 0.703 [0.683, 0.721] |
| 8 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.661 [0.645, 0.677] | 0.501 [0.477, 0.528] | 0.707 [0.692, 0.721] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.660 [0.643, 0.677] | 0.492 [0.467, 0.524] | 0.691 [0.673, 0.709] |
| 10 | [six-head small ResNet, AdamW, MGDA-GN · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.660 [0.646, 0.673] | 0.512 [0.491, 0.535] | 0.688 [0.673, 0.702] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.659 [0.636, 0.682] | 0.528 [0.502, 0.559] | 0.710 [0.692, 0.727] |
| 2 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.666 [0.649, 0.683] | 0.525 [0.497, 0.563] | 0.709 [0.690, 0.727] |
| 3 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.1, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.1_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.597 [0.581, 0.612] | 0.522 [0.501, 0.544] | 0.686 [0.670, 0.702] |
| 4 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.640 [0.624, 0.655] | 0.518 [0.494, 0.546] | 0.684 [0.668, 0.699] |
| 5 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.623 [0.602, 0.644] | 0.517 [0.496, 0.546] | 0.684 [0.668, 0.700] |
| 6 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.627 [0.609, 0.644] | 0.516 [0.494, 0.543] | 0.697 [0.680, 0.713] |
| 7 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003/final_report.md) | seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3 | 0.612 [0.596, 0.627] | 0.515 [0.483, 0.551] | 0.684 [0.666, 0.699] |
| 8 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.636 [0.616, 0.655] | 0.514 [0.495, 0.536] | 0.699 [0.686, 0.712] |
| 9 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.674 [0.657, 0.690] | 0.513 [0.484, 0.548] | 0.700 [0.684, 0.716] |
| 10 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.606 [0.592, 0.619] | 0.513 [0.490, 0.538] | 0.681 [0.667, 0.693] |

All 349 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-pooled-baco--chardonnay--vidal-leafroll-never-uses-cab-franc).

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)

Chance: BA 0.500, AUPRC 0.257. References: logistic regression (204 bands) BA 0.711 [0.691, 0.731], AUPRC 0.377 [0.361, 0.402]; logistic regression (RGB) BA 0.637 [0.613, 0.662], AUPRC 0.365 [0.339, 0.402]; variety-only rule BA 0.766 [0.766, 0.766], AUPRC 0.416 [0.416, 0.416].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.748 [0.734, 0.760] | 0.493 [0.468, 0.526] | 0.778 [0.768, 0.787] |
| 2 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.747 [0.734, 0.758] | 0.493 [0.475, 0.522] | 0.784 [0.773, 0.794] |
| 3 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.742 [0.726, 0.757] | 0.469 [0.449, 0.499] | 0.766 [0.753, 0.779] |
| 4 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.738 [0.721, 0.753] | 0.499 [0.470, 0.532] | 0.766 [0.752, 0.778] |
| 5 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.735 [0.722, 0.750] | 0.490 [0.468, 0.516] | 0.781 [0.770, 0.790] |
| 6 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.735 [0.721, 0.749] | 0.457 [0.439, 0.479] | 0.748 [0.738, 0.758] |
| 7 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.733 [0.714, 0.751] | 0.494 [0.469, 0.527] | 0.763 [0.747, 0.780] |
| 8 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.730 [0.713, 0.748] | 0.504 [0.475, 0.536] | 0.761 [0.746, 0.776] |
| 9 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.729 [0.711, 0.746] | 0.491 [0.472, 0.520] | 0.764 [0.752, 0.778] |
| 10 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.729 [0.713, 0.745] | 0.455 [0.435, 0.481] | 0.746 [0.735, 0.757] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.725 [0.710, 0.740] | 0.512 [0.484, 0.548] | 0.778 [0.762, 0.794] |
| 2 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.718 [0.698, 0.739] | 0.507 [0.481, 0.537] | 0.760 [0.744, 0.777] |
| 3 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.730 [0.713, 0.748] | 0.504 [0.475, 0.536] | 0.761 [0.746, 0.776] |
| 4 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.01, weight decay 0.005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.01_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.697 [0.677, 0.716] | 0.502 [0.481, 0.529] | 0.750 [0.737, 0.764] |
| 5 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.738 [0.721, 0.753] | 0.499 [0.470, 0.532] | 0.766 [0.752, 0.778] |
| 6 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.702 [0.686, 0.718] | 0.497 [0.471, 0.528] | 0.774 [0.761, 0.785] |
| 7 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.721 [0.704, 0.737] | 0.495 [0.468, 0.527] | 0.773 [0.760, 0.784] |
| 8 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.733 [0.714, 0.751] | 0.494 [0.469, 0.527] | 0.763 [0.747, 0.780] |
| 9 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.676 [0.660, 0.691] | 0.494 [0.469, 0.521] | 0.751 [0.738, 0.763] |
| 10 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.747 [0.734, 0.758] | 0.493 [0.475, 0.522] | 0.784 [0.773, 0.794] |

All 293 models: [ALL_RUNS.md](ALL_RUNS.md#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only).

## Red blotch, Baco

Chance: BA 0.500, AUPRC 0.544. References: logistic regression (204 bands) BA 0.548 [0.489, 0.601], AUPRC 0.547 [0.501, 0.613]; logistic regression (RGB) BA 0.559 [0.507, 0.614], AUPRC 0.548 [0.506, 0.611].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.541 [0.490, 0.594] | 0.549 [0.508, 0.608] | 0.507 [0.446, 0.570] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.540 [0.488, 0.592] | 0.552 [0.510, 0.610] | 0.510 [0.448, 0.574] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.539 [0.493, 0.586] | 0.566 [0.527, 0.628] | 0.514 [0.464, 0.565] |
| 5 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.537 [0.491, 0.581] | 0.553 [0.511, 0.619] | 0.516 [0.458, 0.573] |
| 7 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.536 [0.485, 0.588] | 0.549 [0.508, 0.609] | 0.509 [0.445, 0.575] |
| 9 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.526 [0.478, 0.575] | 0.585 [0.542, 0.647] | 0.523 [0.469, 0.579] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] | 0.569 [0.514, 0.630] |
| 2 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] | 0.566 [0.508, 0.627] |
| 3 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] | 0.559 [0.503, 0.616] |
| 4 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] | 0.561 [0.507, 0.620] |
| 5 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.483 [0.437, 0.533] | 0.599 [0.549, 0.658] | 0.519 [0.469, 0.569] |
| 6 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.513 [0.468, 0.560] | 0.596 [0.551, 0.655] | 0.531 [0.483, 0.583] |
| 7 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.518 [0.474, 0.566] | 0.594 [0.547, 0.661] | 0.535 [0.482, 0.591] |
| 8 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.512 [0.466, 0.561] | 0.592 [0.547, 0.657] | 0.537 [0.481, 0.595] |
| 9 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | 5 seeds × 5 folds | 0.526 [0.482, 0.574] | 0.590 [0.544, 0.656] | 0.529 [0.478, 0.586] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.526 [0.478, 0.575] | 0.585 [0.542, 0.647] | 0.523 [0.469, 0.579] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-baco).

## Red blotch, Chardonnay

Chance: BA 0.500, AUPRC 0.352. References: logistic regression (204 bands) BA 0.597 [0.537, 0.656], AUPRC 0.467 [0.396, 0.550]; logistic regression (RGB) BA 0.634 [0.575, 0.694], AUPRC 0.484 [0.419, 0.566].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] | 0.617 [0.555, 0.674] |
| 2 | [small ResNet, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.626 [0.578, 0.673] | 0.490 [0.427, 0.575] | 0.609 [0.555, 0.658] |
| 3 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.579 [0.522, 0.634] |
| 4 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.611 [0.555, 0.667] | 0.479 [0.409, 0.563] | 0.599 [0.532, 0.661] |
| 5 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.611 [0.560, 0.663] | 0.476 [0.412, 0.554] | 0.597 [0.543, 0.648] |
| 6 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | 5 seeds × 5 folds | 0.610 [0.551, 0.666] | 0.516 [0.440, 0.602] | 0.634 [0.568, 0.696] |
| 7 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.609 [0.554, 0.667] | 0.491 [0.422, 0.575] | 0.621 [0.553, 0.685] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.607 [0.557, 0.654] | 0.514 [0.446, 0.588] | 0.577 [0.525, 0.628] |
| 9 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.604 [0.552, 0.654] | 0.502 [0.432, 0.583] | 0.568 [0.510, 0.624] |
| 10 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.603 [0.546, 0.661] | 0.502 [0.428, 0.588] | 0.633 [0.568, 0.694] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.602 [0.548, 0.655] | 0.522 [0.452, 0.600] | 0.584 [0.527, 0.636] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.613 [0.558, 0.666] | 0.522 [0.452, 0.598] | 0.579 [0.522, 0.634] |
| 3 | [CNN, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | 5 seeds × 5 folds | 0.610 [0.551, 0.666] | 0.516 [0.440, 0.602] | 0.634 [0.568, 0.696] |
| 4 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] | 0.617 [0.555, 0.674] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.607 [0.557, 0.654] | 0.514 [0.446, 0.588] | 0.577 [0.525, 0.628] |
| 6 | [CNN + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.546 [0.502, 0.589] | 0.512 [0.441, 0.590] | 0.586 [0.533, 0.638] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.602 [0.547, 0.653] | 0.508 [0.440, 0.585] | 0.586 [0.528, 0.640] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.580 [0.522, 0.634] | 0.505 [0.435, 0.586] | 0.572 [0.512, 0.628] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.596 [0.543, 0.648] | 0.503 [0.433, 0.583] | 0.580 [0.527, 0.634] |
| 10 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.603 [0.546, 0.661] | 0.502 [0.428, 0.588] | 0.633 [0.568, 0.694] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-chardonnay).

## Red blotch, Vidal

Chance: BA 0.500, AUPRC 0.692. References: logistic regression (204 bands) BA 0.538 [0.476, 0.601], AUPRC 0.745 [0.702, 0.790]; logistic regression (RGB) BA 0.528 [0.461, 0.589], AUPRC 0.793 [0.750, 0.833].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] |
| 2 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.570 [0.513, 0.625] | 0.753 [0.711, 0.808] | 0.598 [0.540, 0.655] |
| 3 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.561 [0.509, 0.612] | 0.768 [0.728, 0.814] | 0.587 [0.532, 0.644] |
| 4 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.549 [0.503, 0.594] | 0.739 [0.702, 0.787] | 0.574 [0.521, 0.623] |
| 5 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.548 [0.495, 0.598] | 0.732 [0.697, 0.780] | 0.552 [0.500, 0.606] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.546 [0.490, 0.600] | 0.752 [0.708, 0.802] | 0.577 [0.517, 0.635] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.542 [0.494, 0.590] | 0.760 [0.713, 0.809] | 0.590 [0.534, 0.641] |
| 8 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.539 [0.486, 0.591] | 0.748 [0.711, 0.787] | 0.537 [0.477, 0.590] |
| 9 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.533 [0.485, 0.584] | 0.762 [0.726, 0.800] | 0.561 [0.506, 0.615] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.533 [0.480, 0.581] | 0.732 [0.695, 0.782] | 0.545 [0.490, 0.599] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.561 [0.509, 0.612] | 0.768 [0.728, 0.814] | 0.587 [0.532, 0.644] |
| 2 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.533 [0.485, 0.584] | 0.762 [0.726, 0.800] | 0.561 [0.506, 0.615] |
| 3 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] | 0.565 [0.510, 0.623] |
| 4 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.542 [0.494, 0.590] | 0.760 [0.713, 0.809] | 0.590 [0.534, 0.641] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.570 [0.513, 0.625] | 0.753 [0.711, 0.808] | 0.598 [0.540, 0.655] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.546 [0.490, 0.600] | 0.752 [0.708, 0.802] | 0.577 [0.517, 0.635] |
| 7 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.523 [0.469, 0.575] | 0.750 [0.711, 0.795] | 0.566 [0.514, 0.619] |
| 8 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.539 [0.486, 0.591] | 0.748 [0.711, 0.787] | 0.537 [0.477, 0.590] |
| 9 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.505 [0.450, 0.558] | 0.747 [0.709, 0.786] | 0.532 [0.474, 0.590] |
| 10 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.504 [0.453, 0.555] | 0.746 [0.709, 0.786] | 0.544 [0.486, 0.599] |

All 58 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-vidal).

## Red blotch, pooled, all 998 leaves

Chance: BA 0.500, AUPRC 0.638. References: logistic regression (204 bands) BA 0.663 [0.643, 0.684], AUPRC 0.808 [0.792, 0.825]; logistic regression (RGB) BA 0.641 [0.619, 0.664], AUPRC 0.792 [0.775, 0.811]; variety-only rule BA 0.706 [0.706, 0.706], AUPRC 0.853 [0.853, 0.853].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.712 [0.696, 0.726] | 0.859 [0.850, 0.868] | 0.766 [0.756, 0.777] |
| 2 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.710 [0.697, 0.722] | 0.843 [0.834, 0.853] | 0.752 [0.741, 0.764] |
| 3 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2 | 0.709 [0.696, 0.723] | 0.846 [0.838, 0.855] | 0.758 [0.748, 0.769] |
| 4 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.709 [0.695, 0.722] | 0.841 [0.830, 0.852] | 0.755 [0.742, 0.767] |
| 5 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25/final_report.md) | seed 0 on all 5 folds | 0.709 [0.696, 0.721] | 0.847 [0.838, 0.855] | 0.760 [0.748, 0.771] |
| 6 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.709 [0.691, 0.727] | 0.845 [0.836, 0.855] | 0.760 [0.745, 0.774] |
| 7 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw/final_report.md) | 5 seeds × 5 folds | 0.709 [0.694, 0.722] | 0.849 [0.843, 0.857] | 0.761 [0.752, 0.769] |
| 8 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4 | 0.706 [0.690, 0.721] | 0.849 [0.839, 0.858] | 0.752 [0.741, 0.763] |
| 9 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.706 [0.687, 0.724] | 0.847 [0.838, 0.857] | 0.766 [0.751, 0.781] |
| 10 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.705 [0.694, 0.716] | 0.857 [0.848, 0.866] | 0.764 [0.753, 0.775] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.003_wd0.005/final_report.md) | seed 0 on all 5 folds | 0.704 [0.694, 0.715] | 0.863 [0.856, 0.870] | 0.775 [0.766, 0.783] |
| 2 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 5e-05, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.701 [0.688, 0.714] | 0.862 [0.857, 0.867] | 0.772 [0.764, 0.780] |
| 3 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.687 [0.669, 0.704] | 0.859 [0.851, 0.867] | 0.760 [0.749, 0.771] |
| 4 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.0001/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.693 [0.678, 0.708] | 0.859 [0.852, 0.866] | 0.764 [0.754, 0.774] |
| 5 | [six-head CNN, AdamW, LS · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.712 [0.696, 0.726] | 0.859 [0.850, 0.868] | 0.766 [0.756, 0.777] |
| 6 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.0001/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.705 [0.691, 0.718] | 0.858 [0.848, 0.870] | 0.771 [0.761, 0.780] |
| 7 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.01, weight decay 0.0005, dropout 0.5, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_lr0.01/final_report.md) | seed 0 on all 5 folds | 0.687 [0.674, 0.700] | 0.858 [0.852, 0.864] | 0.764 [0.755, 0.772] |
| 8 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.692 [0.679, 0.704] | 0.858 [0.851, 0.864] | 0.769 [0.759, 0.779] |
| 9 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.699 [0.682, 0.715] | 0.857 [0.849, 0.866] | 0.760 [0.748, 0.772] |
| 10 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw/final_report.md) | 5 seeds × 5 folds | 0.703 [0.690, 0.717] | 0.857 [0.851, 0.864] | 0.769 [0.759, 0.779] |

All 366 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-all-998-leaves).

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

Chance: BA 0.500, AUPRC 0.529. References: logistic regression (204 bands) BA 0.580 [0.557, 0.605], AUPRC 0.646 [0.618, 0.679]; logistic regression (RGB) BA 0.610 [0.588, 0.633], AUPRC 0.663 [0.635, 0.692]; variety-only rule BA 0.619 [0.619, 0.619], AUPRC 0.650 [0.650, 0.650].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [CNN + ECA, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.625 [0.605, 0.643] | 0.639 [0.615, 0.666] | 0.647 [0.627, 0.668] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.003/final_report.md) | 5 seeds × 5 folds | 0.623 [0.603, 0.641] | 0.644 [0.619, 0.673] | 0.640 [0.618, 0.663] |
| 3 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.620 [0.598, 0.641] | 0.652 [0.626, 0.684] | 0.652 [0.628, 0.674] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_lr0.003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.619 [0.598, 0.640] | 0.641 [0.616, 0.670] | 0.646 [0.626, 0.667] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.618 [0.595, 0.640] | 0.656 [0.629, 0.687] | 0.650 [0.629, 0.673] |
| 6 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.618 [0.596, 0.639] | 0.657 [0.629, 0.685] | 0.646 [0.624, 0.666] |
| 7 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.617 [0.592, 0.643] | 0.654 [0.629, 0.680] | 0.651 [0.629, 0.672] |
| 8 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.617 [0.593, 0.640] | 0.650 [0.626, 0.681] | 0.644 [0.620, 0.667] |
| 9 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.616 [0.593, 0.638] | 0.658 [0.632, 0.688] | 0.652 [0.629, 0.675] |
| 10 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.616 [0.590, 0.640] | 0.659 [0.632, 0.688] | 0.651 [0.627, 0.674] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.614 [0.593, 0.636] | 0.659 [0.632, 0.692] | 0.651 [0.629, 0.673] |
| 2 | [CNN, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003/final_report.md) | 5 seeds × 5 folds | 0.616 [0.590, 0.640] | 0.659 [0.632, 0.688] | 0.651 [0.627, 0.674] |
| 3 | [small ResNet + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.609 [0.587, 0.630] | 0.659 [0.632, 0.688] | 0.648 [0.626, 0.671] |
| 4 | [small ResNet + ECA, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.616 [0.593, 0.638] | 0.658 [0.632, 0.688] | 0.652 [0.629, 0.675] |
| 5 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_lr0.0003_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.601 [0.575, 0.627] | 0.658 [0.631, 0.687] | 0.647 [0.624, 0.671] |
| 6 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.604 [0.580, 0.626] | 0.657 [0.629, 0.688] | 0.651 [0.628, 0.673] |
| 7 | [CNN, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_wd0.1/final_report.md) | 5 seeds × 5 folds | 0.618 [0.596, 0.639] | 0.657 [0.629, 0.685] | 0.646 [0.624, 0.666] |
| 8 | [small ResNet, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.601 [0.579, 0.622] | 0.656 [0.630, 0.688] | 0.652 [0.630, 0.674] |
| 9 | [small ResNet, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.618 [0.595, 0.640] | 0.656 [0.629, 0.687] | 0.650 [0.629, 0.673] |
| 10 | [small ResNet, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.5](disease_classification/cnn/results/baco_chardonnay_vidal_lr0.0003_wd0.1_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.600 [0.576, 0.624] | 0.656 [0.628, 0.688] | 0.651 [0.628, 0.674] |

All 46 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal).

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

Chance: BA 0.500, AUPRC 0.529. References: logistic regression (204 bands) BA 0.590 [0.566, 0.615], AUPRC 0.640 [0.616, 0.670]; logistic regression (RGB) BA 0.585 [0.559, 0.611], AUPRC 0.637 [0.607, 0.670]; variety-only rule BA 0.609 [0.609, 0.609], AUPRC 0.647 [0.647, 0.647].

Top 10 by balanced accuracy:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head CNN, AdamW, OSNMF-PGA · 204 bands · AdamW lr 0.003, weight decay 0.01, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003/final_report.md) | seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2 | 0.630 [0.611, 0.648] | 0.648 [0.628, 0.675] | 0.651 [0.633, 0.668] |
| 2 | [six-head small ResNet, AdamW, MGDA-LGN · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.0001/final_report.md) | seed 0 on all 5 folds | 0.629 [0.612, 0.646] | 0.645 [0.623, 0.675] | 0.662 [0.642, 0.682] |
| 3 | [six-head small ResNet, AdamW, MGDA-GN · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_resnet_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 5; seeds 0–4 on folds 1, 4 | 0.627 [0.609, 0.644] | 0.625 [0.604, 0.651] | 0.636 [0.621, 0.652] |
| 4 | [six-head CNN, AdamW, MGDA · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1 | 0.625 [0.609, 0.641] | 0.657 [0.637, 0.682] | 0.660 [0.645, 0.674] |
| 5 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.625 [0.606, 0.643] | 0.651 [0.628, 0.680] | 0.658 [0.640, 0.677] |
| 6 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.003, weight decay 0.1, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_lr0.003_wd0.1/final_report.md) | seed 0 on all 5 folds | 0.624 [0.608, 0.639] | 0.657 [0.636, 0.683] | 0.653 [0.635, 0.670] |
| 7 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.0001, dropout 0.25](disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.621 [0.599, 0.643] | 0.660 [0.636, 0.687] | 0.666 [0.644, 0.688] |
| 8 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw/final_report.md) | 5 seeds × 5 folds | 0.621 [0.603, 0.638] | 0.645 [0.628, 0.665] | 0.646 [0.633, 0.659] |
| 9 | [six-head CNN, AdamW, UPGrad · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.003_wd0.0001/final_report.md) | seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2 | 0.621 [0.604, 0.638] | 0.636 [0.616, 0.661] | 0.648 [0.633, 0.662] |
| 10 | [six-head CNN, AdamW, SVD-PGA · 204 bands · AdamW lr 0.001, weight decay 0.0001, dropout 0.5](moo_single_task_learning/results/small_cnn_adamw_wd0.0001/final_report.md) | seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4 | 0.621 [0.603, 0.638] | 0.630 [0.608, 0.657] | 0.638 [0.622, 0.655] |

Top 10 by AUPRC:

| # | model · bands · setting | seeds | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|
| 1 | [six-head small ResNet, SGD, OSNMF-PGA · 204 bands · SGD lr 0.003, weight decay 0.0005, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003/final_report.md) | seed 0 on all 5 folds | 0.602 [0.588, 0.617] | 0.679 [0.659, 0.703] | 0.665 [0.652, 0.680] |
| 2 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.0003, weight decay 0.01, dropout 0.25](disease_classification/cnn/results/all_dropout0.25_lr0.0003_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.607 [0.585, 0.629] | 0.677 [0.656, 0.700] | 0.662 [0.642, 0.683] |
| 3 | [six-head CNN, AdamW, MGDA-GN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 3, 5; seeds 0–4 on folds 1, 2, 4 | 0.605 [0.584, 0.626] | 0.675 [0.653, 0.700] | 0.665 [0.647, 0.682] |
| 4 | [six-head small ResNet, SGD, UPGrad · 204 bands · SGD lr 0.003, weight decay 5e-05, dropout 0.25, momentum 0.9](moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd5e-05/final_report.md) | seed 0 on all 5 folds | 0.598 [0.581, 0.618] | 0.673 [0.655, 0.691] | 0.664 [0.649, 0.681] |
| 5 | [six-head small ResNet, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 3, 4; seeds 0–4 on folds 2, 5 | 0.607 [0.589, 0.626] | 0.672 [0.652, 0.693] | 0.649 [0.634, 0.663] |
| 6 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/all_rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.590 [0.568, 0.612] | 0.670 [0.648, 0.698] | 0.663 [0.642, 0.683] |
| 7 | [small ResNet + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/all_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.593 [0.574, 0.614] | 0.670 [0.647, 0.698] | 0.654 [0.635, 0.673] |
| 8 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/all_rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.594 [0.573, 0.616] | 0.670 [0.647, 0.695] | 0.653 [0.633, 0.672] |
| 9 | [six-head CNN, AdamW, MGDA-LN · 204 bands · AdamW lr 0.0003, weight decay 0.1, dropout 0.25](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1/final_report.md) | seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5 | 0.604 [0.582, 0.626] | 0.670 [0.642, 0.702] | 0.657 [0.637, 0.677] |
| 10 | [CNN, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](disease_classification/cnn/results/all_rgb/final_report.md) | 5 seeds × 5 folds | 0.593 [0.571, 0.615] | 0.667 [0.644, 0.693] | 0.655 [0.635, 0.675] |

All 366 models: [ALL_RUNS.md](ALL_RUNS.md#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998).
