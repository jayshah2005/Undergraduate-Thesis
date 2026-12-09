# Results, set 1: each method at one setting for all folds

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | logistic regression (RGB) | methods | BA: median (range) |
|---|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 0.675 · 0.693 | 24 | 0.911 (0.895–0.937) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 0.427 · 0.406 | 24 | 0.551 (0.403–0.604) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 0.491 · 0.498 | 24 | 0.561 (0.535–0.580) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 0.422 · 0.100 | 24 | 0.445 (0.384–0.514) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0.637 · 0.365 | 0 |  |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 0.559 · 0.548 | 24 | 0.518 (0.471–0.550) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 0.634 · 0.484 | 24 | 0.596 (0.529–0.628) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 0.528 · 0.793 | 24 | 0.514 (0.480–0.573) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 0.641 · 0.792 | 24 | 0.679 (0.667–0.699) |

## Variety (4 classes), all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| [CNN + CBAM, attention pool](variety_classification/cnn/results/all_attention_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2409 | 0.918 [0.907, 0.928] | 0.974 [0.969, 0.978] |
| [CNN + CBAM, mean pool](variety_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2612 | 0.925 [0.915, 0.934] | 0.974 [0.970, 0.978] |
| [CNN + ECA, attention pool](variety_classification/cnn/results/all_attention_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3341 | 0.905 [0.893, 0.917] | 0.974 [0.969, 0.978] |
| [CNN + ECA, mean pool](variety_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3702 | 0.896 [0.884, 0.908] | 0.962 [0.956, 0.967] |
| [CNN, attention pool](variety_classification/cnn/results/all_lr0.0003_attention/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2681 | 0.895 [0.883, 0.906] | 0.964 [0.959, 0.969] |
| [CNN, mean pool](variety_classification/cnn/results/all/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2919 | 0.913 [0.903, 0.922] | 0.970 [0.965, 0.975] |
| [small ResNet + CBAM, attention pool](variety_classification/cnn/results/all_attention_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3034 | 0.899 [0.889, 0.909] | 0.964 [0.959, 0.969] |
| [small ResNet + CBAM, mean pool](variety_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3569 | 0.912 [0.902, 0.922] | 0.961 [0.956, 0.966] |
| [small ResNet + ECA, attention pool](variety_classification/cnn/results/all_attention_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3053 | 0.909 [0.899, 0.918] | 0.977 [0.973, 0.981] |
| [small ResNet + ECA, mean pool](variety_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3035 | 0.907 [0.895, 0.918] | 0.970 [0.965, 0.975] |
| [small ResNet, attention pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001_attention_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.2791 | 0.914 [0.902, 0.926] | 0.977 [0.973, 0.981] |
| [small ResNet, mean pool](variety_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.1_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.3056 | 0.900 [0.888, 0.912] | 0.958 [0.951, 0.965] |
| [CNN + CBAM, attention pool](variety_classification/cnn/results/rgb_attention_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2047 | 0.937 [0.922, 0.951] | 0.981 [0.974, 0.987] |
| [CNN + CBAM, mean pool](variety_classification/cnn/results/rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.1898 | 0.931 [0.916, 0.945] | 0.978 [0.971, 0.985] |
| [CNN + ECA, attention pool](variety_classification/cnn/results/rgb_attention_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2570 | 0.916 [0.900, 0.931] | 0.972 [0.964, 0.980] |
| [CNN + ECA, mean pool](variety_classification/cnn/results/rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2158 | 0.916 [0.903, 0.930] | 0.970 [0.963, 0.977] |
| [CNN, attention pool](variety_classification/cnn/results/rgb_attention/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2908 | 0.903 [0.886, 0.919] | 0.966 [0.958, 0.974] |
| [CNN, mean pool](variety_classification/cnn/results/rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2213 | 0.918 [0.903, 0.932] | 0.972 [0.964, 0.978] |
| [small ResNet + CBAM, attention pool](variety_classification/cnn/results/rgb_attention_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2097 | 0.911 [0.895, 0.927] | 0.973 [0.964, 0.980] |
| [small ResNet + CBAM, mean pool](variety_classification/cnn/results/rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2063 | 0.911 [0.894, 0.928] | 0.969 [0.961, 0.977] |
| [small ResNet + ECA, attention pool](variety_classification/cnn/results/rgb_attention_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2526 | 0.911 [0.895, 0.926] | 0.963 [0.954, 0.972] |
| [small ResNet + ECA, mean pool](variety_classification/cnn/results/rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2008 | 0.919 [0.905, 0.934] | 0.977 [0.970, 0.983] |
| [small ResNet, attention pool](variety_classification/cnn/results/rgb_attention_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2527 | 0.904 [0.887, 0.920] | 0.968 [0.959, 0.976] |
| [small ResNet, mean pool](variety_classification/cnn/results/rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.2297 | 0.912 [0.895, 0.927] | 0.974 [0.966, 0.980] |

## Leafroll, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.431 |
| *logistic regression* | 204 bands |  |  |  | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] |
| *logistic regression* | RGB |  |  |  | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7528 | 0.555 [0.516, 0.596] | 0.525 [0.488, 0.574] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7609 | 0.594 [0.570, 0.619] | 0.489 [0.459, 0.540] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7470 | 0.572 [0.546, 0.600] | 0.475 [0.450, 0.521] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7397 | 0.590 [0.573, 0.607] | 0.452 [0.435, 0.492] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.604 [0.572, 0.636] | 0.520 [0.481, 0.578] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.7464 | 0.584 [0.556, 0.612] | 0.487 [0.465, 0.532] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7564 | 0.545 [0.505, 0.584] | 0.486 [0.454, 0.543] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7498 | 0.553 [0.546, 0.556] | 0.504 [0.474, 0.558] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.7562 | 0.556 [0.537, 0.577] | 0.488 [0.452, 0.545] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.7563 | 0.548 [0.522, 0.573] | 0.489 [0.461, 0.535] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7688 | 0.576 [0.543, 0.609] | 0.482 [0.452, 0.542] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.7529 | 0.576 [0.551, 0.603] | 0.501 [0.466, 0.560] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8038 | 0.481 [0.439, 0.524] | 0.405 [0.381, 0.444] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8016 | 0.403 [0.366, 0.442] | 0.404 [0.376, 0.455] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8185 | 0.517 [0.466, 0.568] | 0.471 [0.424, 0.537] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8239 | 0.417 [0.383, 0.453] | 0.420 [0.377, 0.479] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8190 | 0.428 [0.388, 0.466] | 0.378 [0.359, 0.417] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8266 | 0.464 [0.417, 0.511] | 0.430 [0.402, 0.481] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8106 | 0.455 [0.414, 0.495] | 0.443 [0.406, 0.501] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8234 | 0.479 [0.438, 0.521] | 0.418 [0.392, 0.464] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8067 | 0.542 [0.503, 0.577] | 0.477 [0.439, 0.531] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8214 | 0.519 [0.474, 0.563] | 0.453 [0.420, 0.512] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8067 | 0.562 [0.534, 0.591] | 0.491 [0.475, 0.527] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8064 | 0.559 [0.543, 0.575] | 0.468 [0.448, 0.512] |

## Leafroll, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  |  |  | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] |
| *logistic regression* | RGB |  |  |  | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6847 | 0.561 [0.533, 0.593] | 0.561 [0.527, 0.608] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6837 | 0.535 [0.499, 0.568] | 0.566 [0.528, 0.612] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6722 | 0.580 [0.548, 0.609] | 0.575 [0.541, 0.615] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6615 | 0.554 [0.526, 0.582] | 0.571 [0.539, 0.611] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.569 [0.540, 0.596] | 0.550 [0.512, 0.600] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6537 | 0.553 [0.517, 0.585] | 0.581 [0.549, 0.620] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6652 | 0.556 [0.524, 0.588] | 0.531 [0.497, 0.582] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6578 | 0.553 [0.521, 0.585] | 0.585 [0.559, 0.617] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6652 | 0.570 [0.546, 0.594] | 0.566 [0.526, 0.616] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6569 | 0.573 [0.542, 0.601] | 0.578 [0.546, 0.617] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6576 | 0.561 [0.533, 0.589] | 0.587 [0.556, 0.625] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6575 | 0.537 [0.506, 0.573] | 0.596 [0.559, 0.637] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7023 | 0.540 [0.492, 0.589] | 0.504 [0.467, 0.562] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7063 | 0.551 [0.499, 0.598] | 0.510 [0.472, 0.568] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7006 | 0.570 [0.525, 0.613] | 0.537 [0.497, 0.595] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7029 | 0.548 [0.507, 0.588] | 0.533 [0.499, 0.589] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7028 | 0.573 [0.528, 0.617] | 0.540 [0.499, 0.603] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6951 | 0.551 [0.510, 0.594] | 0.563 [0.517, 0.624] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.7016 | 0.556 [0.524, 0.592] | 0.552 [0.512, 0.616] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6949 | 0.565 [0.518, 0.613] | 0.587 [0.535, 0.650] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6855 | 0.566 [0.533, 0.602] | 0.567 [0.529, 0.625] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6833 | 0.570 [0.530, 0.606] | 0.586 [0.539, 0.648] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6900 | 0.566 [0.526, 0.602] | 0.567 [0.523, 0.620] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6717 | 0.566 [0.527, 0.602] | 0.557 [0.516, 0.624] |

## Leafroll, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  |  |  | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] |
| *logistic regression* | RGB |  |  |  | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1512 | 0.411 [0.342, 0.485] | 0.089 [0.080, 0.115] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1196 | 0.478 [0.420, 0.543] | 0.106 [0.089, 0.171] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1482 | 0.457 [0.386, 0.536] | 0.089 [0.082, 0.114] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1570 | 0.400 [0.355, 0.452] | 0.099 [0.088, 0.139] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1380 | 0.430 [0.376, 0.495] | 0.087 [0.081, 0.109] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 1.1198 | 0.441 [0.377, 0.512] | 0.098 [0.088, 0.131] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1495 | 0.437 [0.379, 0.502] | 0.100 [0.085, 0.140] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1429 | 0.417 [0.349, 0.484] | 0.108 [0.088, 0.178] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1500 | 0.453 [0.384, 0.522] | 0.102 [0.089, 0.143] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1374 | 0.453 [0.381, 0.518] | 0.092 [0.082, 0.122] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1530 | 0.482 [0.412, 0.552] | 0.099 [0.091, 0.126] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 1.1216 | 0.418 [0.353, 0.490] | 0.085 [0.080, 0.106] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.1934 | 0.503 [0.439, 0.572] | 0.126 [0.094, 0.218] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2030 | 0.432 [0.399, 0.475] | 0.088 [0.076, 0.143] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2143 | 0.481 [0.414, 0.549] | 0.090 [0.084, 0.107] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2135 | 0.491 [0.478, 0.505] | 0.089 [0.087, 0.105] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2278 | 0.480 [0.420, 0.541] | 0.085 [0.082, 0.099] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2327 | 0.384 [0.371, 0.397] | 0.086 [0.084, 0.098] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2081 | 0.514 [0.441, 0.595] | 0.105 [0.089, 0.169] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2309 | 0.458 [0.415, 0.505] | 0.095 [0.088, 0.115] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2318 | 0.419 [0.382, 0.464] | 0.097 [0.087, 0.143] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2208 | 0.435 [0.377, 0.498] | 0.084 [0.079, 0.100] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2142 | 0.408 [0.346, 0.466] | 0.084 [0.080, 0.101] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 1.2098 | 0.450 [0.438, 0.463] | 0.086 [0.084, 0.100] |

## Leafroll, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |

## Red blotch, Baco

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.544 |
| *logistic regression* | 204 bands |  |  |  | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] |
| *logistic regression* | RGB |  |  |  | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6188 | 0.518 [0.466, 0.570] | 0.527 [0.487, 0.578] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6170 | 0.471 [0.424, 0.516] | 0.505 [0.482, 0.547] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6163 | 0.521 [0.486, 0.555] | 0.563 [0.532, 0.615] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6138 | 0.483 [0.437, 0.533] | 0.599 [0.549, 0.658] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6124 | 0.512 [0.467, 0.559] | 0.576 [0.531, 0.640] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_dropout0.25_lr0.003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.6155 | 0.520 [0.465, 0.573] | 0.584 [0.536, 0.651] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6161 | 0.504 [0.456, 0.555] | 0.549 [0.512, 0.610] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.6149 | 0.519 [0.467, 0.570] | 0.563 [0.522, 0.630] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6162 | 0.489 [0.440, 0.538] | 0.550 [0.512, 0.611] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6107 | 0.509 [0.457, 0.559] | 0.562 [0.519, 0.633] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_lr0.0003_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.6137 | 0.533 [0.486, 0.580] | 0.562 [0.525, 0.619] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6134 | 0.508 [0.471, 0.545] | 0.529 [0.497, 0.582] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5999 | 0.496 [0.443, 0.547] | 0.572 [0.529, 0.636] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5978 | 0.521 [0.474, 0.567] | 0.585 [0.537, 0.657] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6017 | 0.513 [0.468, 0.560] | 0.596 [0.551, 0.655] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5999 | 0.512 [0.466, 0.561] | 0.592 [0.547, 0.657] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5975 | 0.536 [0.486, 0.590] | 0.609 [0.562, 0.675] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5986 | 0.526 [0.482, 0.574] | 0.590 [0.544, 0.656] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6025 | 0.506 [0.462, 0.551] | 0.574 [0.532, 0.638] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5971 | 0.518 [0.474, 0.566] | 0.594 [0.547, 0.661] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6003 | 0.526 [0.475, 0.576] | 0.584 [0.538, 0.651] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5975 | 0.529 [0.481, 0.581] | 0.618 [0.567, 0.687] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.6038 | 0.537 [0.487, 0.589] | 0.611 [0.563, 0.677] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/baco_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.5988 | 0.550 [0.497, 0.604] | 0.624 [0.575, 0.690] |

## Red blotch, Chardonnay

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  |  |  | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] |
| *logistic regression* | RGB |  |  |  | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8326 | 0.591 [0.538, 0.642] | 0.489 [0.422, 0.573] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8352 | 0.560 [0.505, 0.614] | 0.498 [0.429, 0.582] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8241 | 0.572 [0.522, 0.622] | 0.462 [0.393, 0.539] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8273 | 0.546 [0.502, 0.589] | 0.512 [0.441, 0.590] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8198 | 0.529 [0.477, 0.576] | 0.476 [0.406, 0.553] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8249 | 0.597 [0.541, 0.648] | 0.490 [0.417, 0.570] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8198 | 0.544 [0.496, 0.589] | 0.486 [0.417, 0.559] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8186 | 0.606 [0.555, 0.655] | 0.497 [0.427, 0.574] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.8236 | 0.623 [0.578, 0.665] | 0.478 [0.413, 0.553] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8247 | 0.590 [0.543, 0.636] | 0.478 [0.410, 0.553] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_dropout0.25_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.8197 | 0.569 [0.519, 0.618] | 0.470 [0.398, 0.552] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8157 | 0.589 [0.537, 0.642] | 0.495 [0.425, 0.580] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8361 | 0.597 [0.540, 0.651] | 0.494 [0.422, 0.581] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8440 | 0.611 [0.555, 0.667] | 0.479 [0.409, 0.563] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8451 | 0.603 [0.546, 0.661] | 0.502 [0.428, 0.588] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8463 | 0.600 [0.542, 0.658] | 0.491 [0.419, 0.577] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8462 | 0.587 [0.531, 0.644] | 0.488 [0.417, 0.574] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8455 | 0.610 [0.551, 0.666] | 0.516 [0.440, 0.602] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8514 | 0.594 [0.538, 0.648] | 0.487 [0.414, 0.576] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8526 | 0.609 [0.554, 0.667] | 0.491 [0.422, 0.575] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8414 | 0.596 [0.539, 0.652] | 0.501 [0.427, 0.585] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8352 | 0.628 [0.576, 0.679] | 0.516 [0.442, 0.597] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8321 | 0.626 [0.578, 0.673] | 0.490 [0.427, 0.575] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/chardonnay_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.8374 | 0.611 [0.560, 0.663] | 0.476 [0.412, 0.554] |

## Red blotch, Vidal

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  |  |  | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] |
| *logistic regression* | RGB |  |  |  | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4032 | 0.480 [0.437, 0.526] | 0.729 [0.700, 0.760] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3974 | 0.549 [0.503, 0.594] | 0.739 [0.702, 0.787] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3996 | 0.510 [0.466, 0.554] | 0.719 [0.681, 0.770] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4034 | 0.486 [0.443, 0.531] | 0.731 [0.698, 0.777] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_dropout0.25_lr0.0003_wd0.1/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 0.4014 | 0.492 [0.445, 0.534] | 0.717 [0.684, 0.764] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_wd0.1/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4009 | 0.519 [0.472, 0.565] | 0.728 [0.692, 0.776] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.3984 | 0.521 [0.475, 0.564] | 0.713 [0.680, 0.761] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3978 | 0.528 [0.480, 0.575] | 0.724 [0.693, 0.771] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4029 | 0.500 [0.456, 0.547] | 0.711 [0.681, 0.752] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_wd0.1_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.1, dropout 0.5 | 5 seeds × 5 folds | 0.4031 | 0.539 [0.484, 0.591] | 0.744 [0.704, 0.795] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.0003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4076 | 0.503 [0.458, 0.549] | 0.721 [0.685, 0.772] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_lr0.003_small_resnet/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.524 [0.471, 0.575] | 0.726 [0.690, 0.775] |
| [CNN + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3939 | 0.533 [0.485, 0.584] | 0.762 [0.726, 0.800] |
| [CNN + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3959 | 0.573 [0.518, 0.628] | 0.762 [0.722, 0.803] |
| [CNN + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3972 | 0.504 [0.453, 0.555] | 0.746 [0.709, 0.786] |
| [CNN + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3964 | 0.505 [0.450, 0.558] | 0.747 [0.709, 0.786] |
| [CNN, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3969 | 0.526 [0.474, 0.578] | 0.729 [0.691, 0.769] |
| [CNN, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3977 | 0.515 [0.461, 0.569] | 0.736 [0.697, 0.776] |
| [small ResNet + CBAM, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4006 | 0.513 [0.462, 0.567] | 0.728 [0.687, 0.771] |
| [small ResNet + CBAM, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4020 | 0.539 [0.486, 0.591] | 0.748 [0.711, 0.787] |
| [small ResNet + ECA, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3953 | 0.504 [0.452, 0.555] | 0.727 [0.687, 0.767] |
| [small ResNet + ECA, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3973 | 0.521 [0.470, 0.571] | 0.740 [0.700, 0.778] |
| [small ResNet, attention pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3945 | 0.494 [0.449, 0.536] | 0.739 [0.698, 0.780] |
| [small ResNet, mean pool](disease_classification/within_variety_disease_cnn/results/vidal_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.3974 | 0.500 [0.454, 0.546] | 0.742 [0.702, 0.781] |

## Red blotch, pooled, all 998 leaves

| method | bands | chosen setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
| *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
| *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |
| [CNN + CBAM, attention pool](disease_classification/cnn/results/all_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4171 | 0.699 [0.679, 0.719] | 0.845 [0.836, 0.856] |
| [CNN + CBAM, mean pool](disease_classification/cnn/results/all_dropout0.25_small_cnn_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.25 | 5 seeds × 5 folds | 0.4166 | 0.681 [0.663, 0.698] | 0.844 [0.834, 0.853] |
| [CNN + ECA, attention pool](disease_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4282 | 0.683 [0.665, 0.701] | 0.826 [0.816, 0.838] |
| [CNN + ECA, mean pool](disease_classification/cnn/results/all_small_cnn_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4282 | 0.685 [0.670, 0.701] | 0.836 [0.827, 0.846] |
| [CNN, attention pool](disease_classification/cnn/results/all_dropout0.25_lr0.0003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4242 | 0.695 [0.677, 0.712] | 0.837 [0.827, 0.849] |
| [CNN, mean pool](disease_classification/cnn/results/all_lr0.003_wd0.0001/final_report.md) | 204 bands | AdamW lr 0.003, weight decay 0.0001, dropout 0.5 | 5 seeds × 5 folds | 0.4261 | 0.679 [0.661, 0.697] | 0.830 [0.819, 0.843] |
| [small ResNet + CBAM, attention pool](disease_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4233 | 0.689 [0.670, 0.708] | 0.842 [0.833, 0.853] |
| [small ResNet + CBAM, mean pool](disease_classification/cnn/results/all_small_resnet_cbam/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4210 | 0.690 [0.671, 0.708] | 0.844 [0.834, 0.854] |
| [small ResNet + ECA, attention pool](disease_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4268 | 0.668 [0.651, 0.687] | 0.835 [0.824, 0.847] |
| [small ResNet + ECA, mean pool](disease_classification/cnn/results/all_small_resnet_eca/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4257 | 0.691 [0.672, 0.708] | 0.842 [0.832, 0.852] |
| [small ResNet, attention pool](disease_classification/cnn/results/all_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4311 | 0.686 [0.667, 0.704] | 0.839 [0.828, 0.849] |
| [small ResNet, mean pool](disease_classification/cnn/results/all_dropout0.25_wd0.0001_small_resnet/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.0001, dropout 0.25 | 5 seeds × 5 folds | 0.4195 | 0.698 [0.681, 0.715] | 0.829 [0.818, 0.842] |
| [CNN + CBAM, attention pool](disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4090 | 0.676 [0.657, 0.695] | 0.844 [0.833, 0.856] |
| [CNN + CBAM, mean pool](disease_classification/cnn/results/all_rgb_small_cnn_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4112 | 0.676 [0.655, 0.696] | 0.838 [0.826, 0.853] |
| [CNN + ECA, attention pool](disease_classification/cnn/results/all_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4209 | 0.674 [0.654, 0.693] | 0.835 [0.825, 0.847] |
| [CNN + ECA, mean pool](disease_classification/cnn/results/all_rgb_small_cnn_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4207 | 0.672 [0.652, 0.691] | 0.837 [0.827, 0.848] |
| [CNN, attention pool](disease_classification/cnn/results/all_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4250 | 0.669 [0.650, 0.688] | 0.838 [0.827, 0.849] |
| [CNN, mean pool](disease_classification/cnn/results/all_rgb/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4151 | 0.671 [0.652, 0.689] | 0.832 [0.823, 0.842] |
| [small ResNet + CBAM, attention pool](disease_classification/cnn/results/all_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4249 | 0.681 [0.664, 0.699] | 0.841 [0.831, 0.852] |
| [small ResNet + CBAM, mean pool](disease_classification/cnn/results/all_rgb_small_resnet_cbam/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4238 | 0.667 [0.648, 0.684] | 0.837 [0.826, 0.849] |
| [small ResNet + ECA, attention pool](disease_classification/cnn/results/all_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4308 | 0.676 [0.657, 0.694] | 0.837 [0.827, 0.848] |
| [small ResNet + ECA, mean pool](disease_classification/cnn/results/all_rgb_small_resnet_eca/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4276 | 0.678 [0.660, 0.696] | 0.834 [0.824, 0.845] |
| [small ResNet, attention pool](disease_classification/cnn/results/all_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4344 | 0.671 [0.653, 0.690] | 0.837 [0.826, 0.847] |
| [small ResNet, mean pool](disease_classification/cnn/results/all_rgb_small_resnet/final_report.md) | RGB | AdamW lr 0.001, weight decay 0.01, dropout 0.5 | 5 seeds × 5 folds | 0.4149 | 0.671 [0.651, 0.690] | 0.832 [0.821, 0.844] |
