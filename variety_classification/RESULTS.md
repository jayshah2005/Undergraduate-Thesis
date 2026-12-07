# Variety: results

Built by `report_runs.py` (repo root) from the variety CNNs (CNN and small ResNet, with and without ECA or CBAM, mean or attention pooling). Same scores, intervals and selection rule as the repo's [RESULTS.md](../RESULTS.md), which picks among every category; what was trained is in [CONFIGURATIONS.md](CONFIGURATIONS.md).

**How to read it.** Every score is on field rows the model never trained on (5 folds, one row each). The model reported for a task is the one whose seed-0 validation loss, averaged over the 5 folds, is lowest; its score is that one model on all 5 test rows. BA: balanced accuracy at P ≥ 0.5 (chance 0.5; variety 0.25). AUPRC: average precision (chance: the share of positive leaves). Brackets: 95% interval. **Highest test** is the best of many models on the test rows themselves, so optimistic. The variety-only rule guesses disease from the variety's disease rate alone.

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | lowest validation loss: BA [95% CI] · AUPRC [95% CI] | model (seeds) | highest test BA · AUPRC (optimistic) |
|---|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 0.675 · 0.693 | **0.937 [0.922, 0.951] · 0.981 [0.974, 0.987]** | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) (5 seeds × 5 folds) | 0.937 · 0.981 |

## Variety (4 classes), all 998 leaves

Chance: BA 0.250, AUPRC 0.250.

Top 10 by mean validation loss (#1 is the model reported above):

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [small ResNet + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.1906 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] | 0.984 [0.982, 0.987] |
| 3 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 4 | [small ResNet + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.2045 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] | 0.988 [0.984, 0.991] |
| 5 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.2088 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |
| 6 | [small ResNet + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | 5 seeds × 5 folds | 0.2089 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] | 0.990 [0.986, 0.993] |
| 7 | [CNN + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.2237 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] | 0.988 [0.985, 0.991] |
| 8 | [CNN + CBAM, attention pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.2370 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] | 0.988 [0.986, 0.990] |
| 9 | [CNN + ECA, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | 5 seeds × 5 folds | 0.2610 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] | 0.989 [0.986, 0.992] |
| 10 | [small ResNet, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_resnet/final_report.md) | 5 seeds × 5 folds | 0.2627 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] | 0.989 [0.986, 0.992] |

Highest test scores (optimistic), top 5 by balanced accuracy:

| # | model · bands · setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|---|---|---|
| 1 | [CNN + CBAM, attention pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1889 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] | 0.993 [0.990, 0.995] |
| 2 | [CNN + CBAM, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.1937 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] | 0.992 [0.989, 0.994] |
| 3 | [CNN + CBAM, mean pool · 204 bands · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 5 seeds × 5 folds | 0.3538 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] | 0.989 [0.987, 0.991] |
| 4 | [CNN, mean pool · 204 bands · AdamW lr 0.003, weight decay 0.0001, dropout 0.5](../variety_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 5 seeds × 5 folds | 0.4958 | 0.921 [0.911, 0.931] | 0.954 [0.947, 0.960] | 0.976 [0.973, 0.979] |
| 5 | [small ResNet + ECA, mean pool · RGB · AdamW lr 0.001, weight decay 0.01, dropout 0.5](../variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | 5 seeds × 5 folds | 0.2088 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] | 0.991 [0.987, 0.993] |

All 58 models of this category: [ALL_RUNS.md](../ALL_RUNS.md#variety-4-classes-all-998-leaves).
