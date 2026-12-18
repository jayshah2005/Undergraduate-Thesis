# Results, set 1: each method at one setting for all folds

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | methods | BA: median (range) |
|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 0.675 · 0.693 | 20 | 0.886 (0.832–0.912) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 0.427 · 0.406 | 24 | 0.538 (0.482–0.574) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 0.491 · 0.498 | 24 | 0.550 (0.525–0.561) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 0.422 · 0.100 | 24 | 0.450 (0.418–0.497) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0.637 · 0.365 | 12 | 0.730 (0.693–0.756) |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 0.559 · 0.548 | 24 | 0.514 (0.490–0.552) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 0.634 · 0.484 | 24 | 0.574 (0.514–0.611) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 0.528 · 0.793 | 24 | 0.513 (0.493–0.530) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 0.641 · 0.792 | 16 | 0.676 (0.669–0.688) |

## Variety (4 classes), all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 | 0.963 |
| *logistic regression* | RGB |  |  |  | 0.675 | 0.693 |
| [CNN + CBAM, attention pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.900 ± 0.019 | 0.967 ± 0.006 |
| [CNN + CBAM, mean pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.912 ± 0.016 | 0.969 ± 0.014 |
| [CNN + ECA, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.886 ± 0.016 | 0.957 ± 0.008 |
| [CNN + ECA, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.891 ± 0.019 | 0.948 ± 0.014 |
| [CNN, attention pool](variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.886 ± 0.009 | 0.950 ± 0.009 |
| [CNN, mean pool](variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.879 ± 0.015 | 0.949 ± 0.021 |
| [small ResNet + CBAM, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.901 ± 0.019 | 0.964 ± 0.005 |
| [small ResNet + CBAM, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.884 ± 0.012 | 0.952 ± 0.016 |
| [small ResNet + ECA, attention pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.910 ± 0.012 | 0.961 ± 0.004 |
| [small ResNet + ECA, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.901 ± 0.020 | 0.952 ± 0.021 |
| [small ResNet, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.895 ± 0.012 | 0.960 ± 0.005 |
| [small ResNet, mean pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.876 ± 0.012 | 0.932 ± 0.016 |
| [six-head CNN, AdamW, LS](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.888 ± 0.014 | 0.958 ± 0.009 |
| [six-head CNN, AdamW, MGDA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.869 ± 0.012 | 0.938 ± 0.018 |
| [six-head CNN, AdamW, MGDA-GN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.861 ± 0.035 | 0.928 ± 0.026 |
| [six-head CNN, AdamW, MGDA-LGN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.871 ± 0.023 | 0.938 ± 0.007 |
| [six-head CNN, AdamW, MGDA-LN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.832 ± 0.038 | 0.904 ± 0.033 |
| [six-head CNN, AdamW, OSNMF-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.871 ± 0.031 | 0.938 ± 0.026 |
| [six-head CNN, AdamW, SVD-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.838 ± 0.017 | 0.921 ± 0.019 |
| [six-head CNN, AdamW, UPGrad](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.895 ± 0.008 | 0.962 ± 0.010 |

*Not shown yet: 18 more methods, waiting for their settings to finish (21 of 246 settings done). Methods with no finished setting are not counted.*

## Leafroll, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.431 |
| *logistic regression* | 204 bands |  |  |  | 0.438 | 0.424 |
| *logistic regression* | RGB |  |  |  | 0.427 | 0.406 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7496 | 0.569 ± 0.024 | 0.510 ± 0.032 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7470 | 0.557 ± 0.043 | 0.492 ± 0.043 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7409 | 0.534 ± 0.047 | 0.483 ± 0.019 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.7377 | 0.548 ± 0.053 | 0.471 ± 0.023 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.555 ± 0.041 | 0.519 ± 0.030 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.7464 | 0.538 ± 0.026 | 0.499 ± 0.017 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7501 | 0.561 ± 0.054 | 0.506 ± 0.018 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.7489 | 0.541 ± 0.040 | 0.506 ± 0.009 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.562 ± 0.047 | 0.494 ± 0.027 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7527 | 0.536 ± 0.041 | 0.473 ± 0.024 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7617 | 0.574 ± 0.026 | 0.495 ± 0.017 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.537 ± 0.053 | 0.484 ± 0.045 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7900 | 0.499 ± 0.055 | 0.437 ± 0.037 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7921 | 0.505 ± 0.058 | 0.439 ± 0.049 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8078 | 0.482 ± 0.069 | 0.429 ± 0.056 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8089 | 0.512 ± 0.034 | 0.447 ± 0.031 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7970 | 0.525 ± 0.058 | 0.476 ± 0.052 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8037 | 0.532 ± 0.039 | 0.469 ± 0.023 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8080 | 0.528 ± 0.043 | 0.455 ± 0.020 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8197 | 0.523 ± 0.034 | 0.465 ± 0.015 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7962 | 0.570 ± 0.024 | 0.493 ± 0.055 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7873 | 0.555 ± 0.053 | 0.486 ± 0.029 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7930 | 0.544 ± 0.059 | 0.463 ± 0.045 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7922 | 0.525 ± 0.022 | 0.458 ± 0.039 |

## Leafroll, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  |  |  | 0.533 | 0.482 |
| *logistic regression* | RGB |  |  |  | 0.491 | 0.498 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6680 | 0.525 ± 0.016 | 0.526 ± 0.038 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6641 | 0.539 ± 0.022 | 0.549 ± 0.018 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6528 | 0.543 ± 0.026 | 0.564 ± 0.017 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6474 | 0.540 ± 0.016 | 0.555 ± 0.015 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.554 ± 0.017 | 0.557 ± 0.017 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.538 ± 0.033 | 0.557 ± 0.064 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6618 | 0.545 ± 0.027 | 0.562 ± 0.017 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6557 | 0.553 ± 0.013 | 0.545 ± 0.028 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6570 | 0.557 ± 0.019 | 0.560 ± 0.014 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6566 | 0.546 ± 0.027 | 0.552 ± 0.015 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6576 | 0.553 ± 0.028 | 0.565 ± 0.027 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6575 | 0.540 ± 0.014 | 0.561 ± 0.035 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6863 | 0.527 ± 0.026 | 0.526 ± 0.024 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6756 | 0.551 ± 0.007 | 0.529 ± 0.028 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6922 | 0.546 ± 0.022 | 0.536 ± 0.041 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6941 | 0.560 ± 0.026 | 0.541 ± 0.014 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6806 | 0.553 ± 0.009 | 0.558 ± 0.025 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6838 | 0.561 ± 0.021 | 0.537 ± 0.028 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6897 | 0.557 ± 0.029 | 0.540 ± 0.029 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6891 | 0.549 ± 0.030 | 0.542 ± 0.029 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6760 | 0.550 ± 0.030 | 0.533 ± 0.041 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6635 | 0.545 ± 0.016 | 0.559 ± 0.038 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6778 | 0.550 ± 0.025 | 0.554 ± 0.032 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.0003_wd0.1_small_resnet/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6697 | 0.557 ± 0.020 | 0.550 ± 0.047 |

## Leafroll, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  |  |  | 0.457 | 0.115 |
| *logistic regression* | RGB |  |  |  | 0.422 | 0.100 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.0987 | 0.418 ± 0.029 | 0.114 ± 0.033 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1158 | 0.429 ± 0.024 | 0.110 ± 0.019 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1401 | 0.452 ± 0.026 | 0.088 ± 0.007 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1250 | 0.497 ± 0.033 | 0.119 ± 0.012 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1380 | 0.451 ± 0.061 | 0.109 ± 0.030 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1198 | 0.455 ± 0.006 | 0.107 ± 0.014 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 1.1332 | 0.443 ± 0.021 | 0.104 ± 0.011 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 1.1362 | 0.438 ± 0.038 | 0.116 ± 0.025 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1134 | 0.474 ± 0.035 | 0.106 ± 0.006 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1374 | 0.460 ± 0.032 | 0.103 ± 0.014 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1252 | 0.441 ± 0.014 | 0.103 ± 0.022 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1216 | 0.431 ± 0.028 | 0.097 ± 0.019 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1583 | 0.477 ± 0.063 | 0.112 ± 0.024 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1825 | 0.474 ± 0.029 | 0.112 ± 0.034 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1931 | 0.426 ± 0.038 | 0.099 ± 0.025 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 1.2001 | 0.442 ± 0.012 | 0.102 ± 0.014 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.2094 | 0.430 ± 0.033 | 0.087 ± 0.005 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.2058 | 0.450 ± 0.030 | 0.091 ± 0.012 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 1.1710 | 0.477 ± 0.043 | 0.128 ± 0.051 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2025 | 0.462 ± 0.037 | 0.106 ± 0.021 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.1_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.2095 | 0.433 ± 0.044 | 0.091 ± 0.009 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.2018 | 0.442 ± 0.040 | 0.111 ± 0.033 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 1.1970 | 0.464 ± 0.032 | 0.113 ± 0.027 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.1_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1937 | 0.461 ± 0.050 | 0.090 ± 0.006 |

## Leafroll, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 | 0.377 |
| *logistic regression* | RGB |  |  |  | 0.637 | 0.365 |
| *variety-only rule* |  |  |  |  | 0.766 | 0.416 |
| [CNN, attention pool](disease_classification/cnn/results/all998_dropout0.25_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8093 | 0.719 ± 0.017 | 0.439 ± 0.024 |
| [CNN, mean pool](disease_classification/cnn/results/all998_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8176 | 0.699 ± 0.031 | 0.433 ± 0.034 |
| [small ResNet, attention pool](disease_classification/cnn/results/all998_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8145 | 0.713 ± 0.012 | 0.445 ± 0.013 |
| [small ResNet, mean pool](disease_classification/cnn/results/all998_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8092 | 0.693 ± 0.019 | 0.421 ± 0.036 |
| [six-head CNN, AdamW, LS](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.756 ± 0.008 | 0.443 ± 0.031 |
| [six-head CNN, AdamW, MGDA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.733 ± 0.017 | 0.441 ± 0.033 |
| [six-head CNN, AdamW, MGDA-GN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.731 ± 0.010 | 0.400 ± 0.015 |
| [six-head CNN, AdamW, MGDA-LGN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.733 ± 0.011 | 0.420 ± 0.027 |
| [six-head CNN, AdamW, MGDA-LN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.729 ± 0.010 | 0.418 ± 0.038 |
| [six-head CNN, AdamW, OSNMF-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.748 ± 0.009 | 0.445 ± 0.045 |
| [six-head CNN, AdamW, SVD-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.719 ± 0.024 | 0.428 ± 0.038 |
| [six-head CNN, AdamW, UPGrad](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.747 ± 0.017 | 0.436 ± 0.027 |

*Not shown yet: 14 more methods, waiting for their settings to finish (31 of 174 settings done). Methods with no finished setting are not counted.*

## Red blotch, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.544 |
| *logistic regression* | 204 bands |  |  |  | 0.548 | 0.547 |
| *logistic regression* | RGB |  |  |  | 0.559 | 0.548 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6132 | 0.511 ± 0.030 | 0.551 ± 0.015 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6144 | 0.505 ± 0.029 | 0.545 ± 0.039 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6104 | 0.515 ± 0.024 | 0.551 ± 0.018 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6106 | 0.490 ± 0.019 | 0.548 ± 0.035 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6124 | 0.514 ± 0.019 | 0.571 ± 0.026 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6155 | 0.505 ± 0.024 | 0.571 ± 0.022 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6143 | 0.493 ± 0.016 | 0.540 ± 0.012 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6121 | 0.500 ± 0.008 | 0.549 ± 0.016 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6135 | 0.505 ± 0.024 | 0.561 ± 0.014 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6098 | 0.507 ± 0.039 | 0.548 ± 0.031 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6137 | 0.507 ± 0.020 | 0.557 ± 0.020 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6134 | 0.493 ± 0.029 | 0.539 ± 0.019 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.5975 | 0.506 ± 0.010 | 0.583 ± 0.015 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.1_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.5966 | 0.527 ± 0.017 | 0.603 ± 0.038 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6009 | 0.515 ± 0.013 | 0.579 ± 0.015 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.5985 | 0.514 ± 0.018 | 0.589 ± 0.019 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.5971 | 0.528 ± 0.016 | 0.592 ± 0.019 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.5971 | 0.527 ± 0.021 | 0.608 ± 0.032 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.5959 | 0.528 ± 0.020 | 0.614 ± 0.036 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.5886 | 0.552 ± 0.027 | 0.614 ± 0.019 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.5966 | 0.533 ± 0.022 | 0.583 ± 0.017 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.5966 | 0.523 ± 0.014 | 0.599 ± 0.008 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.5959 | 0.547 ± 0.006 | 0.611 ± 0.032 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.0003_small_resnet/final_report.md) | RGB | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.5961 | 0.529 ± 0.008 | 0.605 ± 0.022 |

## Red blotch, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  |  |  | 0.597 | 0.467 |
| *logistic regression* | RGB |  |  |  | 0.634 | 0.484 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8181 | 0.554 ± 0.037 | 0.512 ± 0.023 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8204 | 0.555 ± 0.031 | 0.480 ± 0.031 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8226 | 0.524 ± 0.049 | 0.449 ± 0.010 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8240 | 0.514 ± 0.025 | 0.465 ± 0.040 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8198 | 0.515 ± 0.033 | 0.462 ± 0.019 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8249 | 0.547 ± 0.050 | 0.464 ± 0.038 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8167 | 0.532 ± 0.029 | 0.470 ± 0.038 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8098 | 0.526 ± 0.034 | 0.467 ± 0.020 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8226 | 0.521 ± 0.048 | 0.455 ± 0.025 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.8119 | 0.547 ± 0.069 | 0.469 ± 0.025 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8157 | 0.591 ± 0.028 | 0.480 ± 0.027 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8157 | 0.561 ± 0.019 | 0.479 ± 0.023 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.8287 | 0.602 ± 0.039 | 0.491 ± 0.030 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8319 | 0.572 ± 0.054 | 0.460 ± 0.032 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8337 | 0.601 ± 0.031 | 0.495 ± 0.015 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8381 | 0.611 ± 0.028 | 0.504 ± 0.019 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8298 | 0.600 ± 0.021 | 0.493 ± 0.021 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8354 | 0.606 ± 0.040 | 0.503 ± 0.024 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8376 | 0.596 ± 0.014 | 0.502 ± 0.009 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8419 | 0.576 ± 0.016 | 0.500 ± 0.017 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8303 | 0.580 ± 0.047 | 0.458 ± 0.031 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8281 | 0.599 ± 0.016 | 0.482 ± 0.035 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.8294 | 0.595 ± 0.016 | 0.484 ± 0.028 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.8291 | 0.576 ± 0.014 | 0.482 ± 0.042 |

## Red blotch, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  |  |  | 0.538 | 0.745 |
| *logistic regression* | RGB |  |  |  | 0.528 | 0.793 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.523 ± 0.035 | 0.718 ± 0.009 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3966 | 0.499 ± 0.024 | 0.719 ± 0.019 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3996 | 0.507 ± 0.025 | 0.720 ± 0.012 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3977 | 0.521 ± 0.025 | 0.718 ± 0.015 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4014 | 0.497 ± 0.017 | 0.709 ± 0.008 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4009 | 0.525 ± 0.051 | 0.722 ± 0.027 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3967 | 0.512 ± 0.011 | 0.721 ± 0.010 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3973 | 0.512 ± 0.028 | 0.725 ± 0.009 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4029 | 0.493 ± 0.018 | 0.712 ± 0.023 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3999 | 0.530 ± 0.036 | 0.743 ± 0.021 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4022 | 0.522 ± 0.015 | 0.716 ± 0.014 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.517 ± 0.051 | 0.728 ± 0.017 |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3939 | 0.525 ± 0.028 | 0.748 ± 0.020 |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3915 | 0.523 ± 0.017 | 0.734 ± 0.004 |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3897 | 0.512 ± 0.010 | 0.741 ± 0.008 |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_wd0.0001_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3929 | 0.504 ± 0.013 | 0.740 ± 0.010 |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3934 | 0.512 ± 0.022 | 0.740 ± 0.014 |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3955 | 0.517 ± 0.025 | 0.736 ± 0.013 |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3978 | 0.518 ± 0.016 | 0.738 ± 0.005 |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.3987 | 0.513 ± 0.007 | 0.745 ± 0.007 |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3915 | 0.503 ± 0.014 | 0.737 ± 0.013 |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.1_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3937 | 0.518 ± 0.016 | 0.739 ± 0.010 |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3927 | 0.504 ± 0.039 | 0.737 ± 0.009 |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3926 | 0.497 ± 0.018 | 0.727 ± 0.002 |

## Red blotch, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 | 0.808 |
| *logistic regression* | RGB |  |  |  | 0.641 | 0.792 |
| *variety-only rule* |  |  |  |  | 0.706 | 0.853 |
| [CNN + CBAM, attention pool](disease_classification/cnn/results/all_dropout0.25_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4161 | 0.678 ± 0.016 | 0.834 ± 0.008 |
| [CNN + CBAM, mean pool](disease_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4166 | 0.669 ± 0.014 | 0.830 ± 0.010 |
| [CNN, attention pool](disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4242 | 0.671 ± 0.013 | 0.827 ± 0.012 |
| [CNN, mean pool](disease_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4261 | 0.676 ± 0.012 | 0.821 ± 0.008 |
| [small ResNet + CBAM, attention pool](disease_classification/cnn/results/all_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4187 | 0.676 ± 0.011 | 0.830 ± 0.010 |
| [small ResNet + CBAM, mean pool](disease_classification/cnn/results/all_lr0.0003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4208 | 0.676 ± 0.005 | 0.835 ± 0.003 |
| [small ResNet, attention pool](disease_classification/cnn/results/all_dropout0.25_lr0.003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4214 | 0.678 ± 0.013 | 0.822 ± 0.010 |
| [small ResNet, mean pool](disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4195 | 0.673 ± 0.008 | 0.817 ± 0.010 |
| [six-head CNN, AdamW, LS](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.687 ± 0.017 | 0.850 ± 0.004 |
| [six-head CNN, AdamW, MGDA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.675 ± 0.015 | 0.830 ± 0.011 |
| [six-head CNN, AdamW, MGDA-GN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.677 ± 0.012 | 0.837 ± 0.009 |
| [six-head CNN, AdamW, MGDA-LGN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.681 ± 0.013 | 0.839 ± 0.011 |
| [six-head CNN, AdamW, MGDA-LN](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.680 ± 0.010 | 0.834 ± 0.005 |
| [six-head CNN, AdamW, OSNMF-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.671 ± 0.023 | 0.836 ± 0.007 |
| [six-head CNN, AdamW, SVD-PGA](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.672 ± 0.013 | 0.834 ± 0.007 |
| [six-head CNN, AdamW, UPGrad](moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.688 ± 0.007 | 0.844 ± 0.004 |

*Not shown yet: 22 more methods, waiting for their settings to finish (24 of 318 settings done). Methods with no finished setting are not counted.*
