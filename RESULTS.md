# Results, set 1: each method at one setting for all folds

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | methods | BA: median (range) |
|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 0.675 · 0.693 | 12 | 0.911 (0.895–0.921) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 0.427 · 0.406 | 14 | 0.574 (0.558–0.604) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 0.491 · 0.498 | 14 | 0.555 (0.537–0.569) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 0.422 · 0.100 | 14 | 0.429 (0.391–0.554) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0.637 · 0.365 | 0 |  |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 0.559 · 0.548 | 14 | 0.510 (0.460–0.544) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 0.634 · 0.484 | 14 | 0.563 (0.483–0.612) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 0.528 · 0.793 | 14 | 0.510 (0.492–0.547) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 0.641 · 0.792 | 3 | 0.681 (0.679–0.698) |

## Variety (4 classes), all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| [CNN + CBAM, attention pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2201 | 0.920 [0.908, 0.931] | 0.979 [0.975, 0.982] |
| [CNN + CBAM, mean pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2120 | 0.906 [0.896, 0.916] | 0.978 [0.975, 0.981] |
| [CNN + ECA, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2487 | 0.897 [0.886, 0.908] | 0.970 [0.966, 0.973] |
| [CNN + ECA, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3065 | 0.919 [0.910, 0.929] | 0.967 [0.961, 0.972] |
| [CNN, attention pool](variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.895 [0.883, 0.906] | 0.964 [0.959, 0.969] |
| [CNN, mean pool](variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] |
| [small ResNet + CBAM, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2561 | 0.915 [0.905, 0.924] | 0.970 [0.966, 0.973] |
| [small ResNet + CBAM, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.2565 | 0.908 [0.896, 0.920] | 0.972 [0.968, 0.977] |
| [small ResNet + ECA, attention pool](variety_classification/cnn/results/all_lr0.0003_wd0.1_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.2617 | 0.921 [0.911, 0.931] | 0.976 [0.971, 0.980] |
| [small ResNet + ECA, mean pool](variety_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2547 | 0.909 [0.897, 0.921] | 0.973 [0.968, 0.977] |
| [small ResNet, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| [small ResNet, mean pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] |

*Not shown yet: 20 more methods, waiting for their settings to finish (28 of 240 settings done). Methods with no finished setting are not counted.*

## Leafroll, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.431 |
| *logistic regression* | 204 bands |  |  |  | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] |
| *logistic regression* | RGB |  |  |  | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7496 | 0.582 [0.559, 0.607] | 0.474 [0.452, 0.521] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7470 | 0.601 [0.587, 0.615] | 0.486 [0.458, 0.539] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7409 | 0.567 [0.532, 0.603] | 0.497 [0.462, 0.554] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.7377 | 0.566 [0.549, 0.583] | 0.471 [0.451, 0.510] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.604 [0.572, 0.636] | 0.520 [0.481, 0.578] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.7464 | 0.584 [0.556, 0.612] | 0.487 [0.465, 0.532] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.7501 | 0.572 [0.544, 0.604] | 0.501 [0.467, 0.561] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.7489 | 0.560 [0.556, 0.567] | 0.499 [0.473, 0.552] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.572 [0.543, 0.604] | 0.477 [0.451, 0.532] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7527 | 0.558 [0.532, 0.586] | 0.477 [0.444, 0.529] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7617 | 0.587 [0.559, 0.615] | 0.495 [0.467, 0.545] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.576 [0.551, 0.603] | 0.501 [0.466, 0.560] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.7970 | 0.578 [0.550, 0.604] | 0.465 [0.444, 0.511] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8037 | 0.565 [0.541, 0.590] | 0.460 [0.439, 0.506] |

*Not shown yet: 10 more methods, waiting for their settings to finish (34 of 180 settings done). Methods with no finished setting are not counted.*

## Leafroll, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  |  |  | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] |
| *logistic regression* | RGB |  |  |  | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6680 | 0.537 [0.501, 0.572] | 0.558 [0.521, 0.601] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6641 | 0.553 [0.525, 0.581] | 0.562 [0.526, 0.608] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6528 | 0.557 [0.533, 0.585] | 0.584 [0.555, 0.618] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6474 | 0.549 [0.516, 0.581] | 0.566 [0.535, 0.601] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.569 [0.540, 0.596] | 0.550 [0.512, 0.600] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.553 [0.517, 0.585] | 0.581 [0.549, 0.620] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6618 | 0.549 [0.518, 0.577] | 0.569 [0.536, 0.611] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6557 | 0.559 [0.527, 0.591] | 0.538 [0.510, 0.588] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6570 | 0.569 [0.541, 0.596] | 0.567 [0.538, 0.604] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6566 | 0.537 [0.502, 0.573] | 0.565 [0.534, 0.607] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6576 | 0.561 [0.533, 0.589] | 0.587 [0.556, 0.625] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6575 | 0.537 [0.506, 0.573] | 0.596 [0.559, 0.637] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6806 | 0.567 [0.528, 0.603] | 0.578 [0.534, 0.634] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6838 | 0.561 [0.525, 0.596] | 0.551 [0.515, 0.612] |

*Not shown yet: 10 more methods, waiting for their settings to finish (34 of 180 settings done). Methods with no finished setting are not counted.*

## Leafroll, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  |  |  | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] |
| *logistic regression* | RGB |  |  |  | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.0987 | 0.391 [0.382, 0.402] | 0.083 [0.081, 0.096] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1158 | 0.440 [0.420, 0.460] | 0.089 [0.085, 0.111] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1401 | 0.420 [0.355, 0.489] | 0.086 [0.079, 0.111] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1250 | 0.554 [0.481, 0.629] | 0.120 [0.105, 0.168] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1380 | 0.430 [0.376, 0.495] | 0.087 [0.081, 0.109] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1198 | 0.441 [0.377, 0.512] | 0.098 [0.088, 0.131] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 1.1332 | 0.406 [0.352, 0.465] | 0.090 [0.081, 0.114] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 1.1362 | 0.398 [0.328, 0.464] | 0.093 [0.081, 0.132] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 1.1134 | 0.484 [0.406, 0.566] | 0.103 [0.087, 0.146] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1374 | 0.453 [0.381, 0.518] | 0.092 [0.082, 0.122] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1252 | 0.426 [0.377, 0.480] | 0.086 [0.080, 0.107] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1216 | 0.418 [0.353, 0.490] | 0.085 [0.080, 0.106] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.2094 | 0.440 [0.376, 0.502] | 0.082 [0.080, 0.094] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_dropout0.25_lr0.003/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.2058 | 0.427 [0.414, 0.443] | 0.082 [0.080, 0.092] |

*Not shown yet: 10 more methods, waiting for their settings to finish (34 of 180 settings done). Methods with no finished setting are not counted.*

## Leafroll, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |

*Not shown yet: 18 more methods, waiting for their settings to finish (25 of 204 settings done). Methods with no finished setting are not counted.*

## Red blotch, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.544 |
| *logistic regression* | 204 bands |  |  |  | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] |
| *logistic regression* | RGB |  |  |  | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6132 | 0.512 [0.468, 0.559] | 0.559 [0.518, 0.621] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.6144 | 0.460 [0.412, 0.511] | 0.517 [0.485, 0.574] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.6104 | 0.492 [0.455, 0.531] | 0.536 [0.501, 0.594] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6106 | 0.496 [0.440, 0.551] | 0.539 [0.492, 0.601] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6124 | 0.512 [0.467, 0.559] | 0.576 [0.531, 0.640] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6155 | 0.520 [0.465, 0.573] | 0.584 [0.536, 0.651] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6143 | 0.507 [0.461, 0.553] | 0.544 [0.505, 0.607] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6121 | 0.513 [0.462, 0.564] | 0.545 [0.504, 0.611] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6135 | 0.476 [0.426, 0.526] | 0.547 [0.507, 0.612] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6098 | 0.495 [0.444, 0.549] | 0.538 [0.499, 0.603] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6137 | 0.513 [0.462, 0.563] | 0.553 [0.510, 0.619] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6134 | 0.508 [0.471, 0.545] | 0.529 [0.497, 0.582] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_wd0.0001/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.5971 | 0.544 [0.496, 0.596] | 0.606 [0.560, 0.670] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_dropout0.25_wd0.0001/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.5971 | 0.535 [0.490, 0.584] | 0.617 [0.568, 0.686] |

*Not shown yet: 10 more methods, waiting for their settings to finish (34 of 180 settings done). Methods with no finished setting are not counted.*

## Red blotch, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  |  |  | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] |
| *logistic regression* | RGB |  |  |  | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8181 | 0.523 [0.468, 0.577] | 0.526 [0.454, 0.607] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8204 | 0.605 [0.550, 0.658] | 0.494 [0.423, 0.577] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.8226 | 0.561 [0.512, 0.608] | 0.460 [0.394, 0.538] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8240 | 0.483 [0.436, 0.531] | 0.485 [0.411, 0.569] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8198 | 0.529 [0.477, 0.576] | 0.476 [0.406, 0.553] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8249 | 0.597 [0.541, 0.648] | 0.490 [0.417, 0.570] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8167 | 0.556 [0.504, 0.606] | 0.474 [0.405, 0.553] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8098 | 0.536 [0.484, 0.588] | 0.476 [0.405, 0.551] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8226 | 0.566 [0.512, 0.618] | 0.456 [0.388, 0.532] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.8119 | 0.561 [0.509, 0.610] | 0.481 [0.412, 0.560] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8157 | 0.565 [0.514, 0.615] | 0.497 [0.427, 0.583] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8157 | 0.589 [0.537, 0.642] | 0.495 [0.425, 0.580] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_dropout0.25_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.8298 | 0.612 [0.562, 0.660] | 0.499 [0.431, 0.580] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_lr0.003_wd0.1/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8354 | 0.605 [0.549, 0.662] | 0.510 [0.435, 0.593] |

*Not shown yet: 10 more methods, waiting for their settings to finish (34 of 180 settings done). Methods with no finished setting are not counted.*

## Red blotch, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  |  |  | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] |
| *logistic regression* | RGB |  |  |  | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_wd0.0001_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.516 [0.466, 0.564] | 0.720 [0.688, 0.768] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3966 | 0.502 [0.456, 0.545] | 0.717 [0.689, 0.758] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3996 | 0.510 [0.466, 0.554] | 0.719 [0.681, 0.770] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.3977 | 0.529 [0.483, 0.573] | 0.718 [0.687, 0.763] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4014 | 0.492 [0.445, 0.534] | 0.717 [0.684, 0.764] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4009 | 0.519 [0.472, 0.565] | 0.728 [0.692, 0.776] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3967 | 0.508 [0.465, 0.552] | 0.721 [0.687, 0.767] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3973 | 0.511 [0.468, 0.551] | 0.727 [0.697, 0.770] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4029 | 0.500 [0.456, 0.547] | 0.711 [0.681, 0.752] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.0001_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3999 | 0.547 [0.496, 0.595] | 0.744 [0.705, 0.791] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4022 | 0.500 [0.451, 0.547] | 0.735 [0.692, 0.779] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.524 [0.471, 0.575] | 0.726 [0.690, 0.775] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3934 | 0.516 [0.463, 0.570] | 0.737 [0.699, 0.778] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_lr0.003_wd0.0001/final_report.md) | RGB | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.3955 | 0.505 [0.452, 0.559] | 0.742 [0.703, 0.782] |

*Not shown yet: 10 more methods, waiting for their settings to finish (33 of 180 settings done). Methods with no finished setting are not counted.*

## Red blotch, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
| *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
| *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |
| [CNN + CBAM, mean pool](disease_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4166 | 0.681 [0.663, 0.698] | 0.844 [0.834, 0.853] |
| [CNN, mean pool](disease_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4261 | 0.679 [0.661, 0.697] | 0.830 [0.819, 0.843] |
| [small ResNet, mean pool](disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4195 | 0.698 [0.681, 0.715] | 0.829 [0.818, 0.842] |

*Not shown yet: 29 more methods, waiting for their settings to finish (43 of 402 settings done). Methods with no finished setting are not counted.*
