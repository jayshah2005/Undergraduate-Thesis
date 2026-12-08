# Red-edge test: every metric

Same leaves, folds and resamples as [final_report.md](final_report.md). Sensitivity = recall on infected leaves; a leaf is called infected at P ≥ 0.5.

## Red blotch, Chardonnay: primary

| model | bal_acc | auc | auprc | accuracy | sensitivity | specificity | precision | f1 |
|---|---|---|---|---|---|---|---|---|
| red-edge model (5 features) | 0.611 [0.551, 0.667] | 0.613 [0.542, 0.680] | 0.519 [0.444, 0.596] | 0.620 [0.564, 0.672] | 0.580 [0.488, 0.671] | 0.642 [0.574, 0.710] | 0.468 [0.405, 0.529] | 0.518 [0.447, 0.584] |
| one band, chosen on training rows | 0.625 [0.566, 0.683] | 0.632 [0.559, 0.699] | 0.540 [0.468, 0.618] | 0.632 [0.576, 0.688] | 0.602 [0.511, 0.693] | 0.648 [0.586, 0.716] | 0.482 [0.421, 0.547] | 0.535 [0.465, 0.603] |
| logistic regression, 204 bands | 0.597 [0.537, 0.656] | 0.566 [0.491, 0.637] | 0.467 [0.396, 0.550] | 0.612 [0.556, 0.668] | 0.545 [0.443, 0.636] | 0.648 [0.580, 0.716] | 0.457 [0.392, 0.525] | 0.497 [0.421, 0.567] |

| model | TP | FN | FP | TN |
|---|---|---|---|---|
| red-edge model (5 features) | 51 | 37 | 58 | 104 |
| one band, chosen on training rows | 53 | 35 | 57 | 105 |
| logistic regression, 204 bands | 48 | 40 | 57 | 105 |

## Red blotch, Vidal: secondary (other white variety)

| model | bal_acc | auc | auprc | accuracy | sensitivity | specificity | precision | f1 |
|---|---|---|---|---|---|---|---|---|
| red-edge model (5 features) | 0.546 [0.482, 0.610] | 0.597 [0.530, 0.665] | 0.768 [0.719, 0.826] | 0.536 [0.476, 0.596] | 0.520 [0.451, 0.595] | 0.571 [0.468, 0.675] | 0.732 [0.677, 0.789] | 0.608 [0.544, 0.669] |
| one band, chosen on training rows | 0.560 [0.502, 0.619] | 0.605 [0.541, 0.669] | 0.756 [0.712, 0.812] | 0.536 [0.480, 0.592] | 0.497 [0.434, 0.566] | 0.623 [0.532, 0.715] | 0.748 [0.694, 0.804] | 0.597 [0.536, 0.655] |
| logistic regression, 204 bands | 0.538 [0.476, 0.601] | 0.566 [0.492, 0.636] | 0.745 [0.702, 0.790] | 0.560 [0.504, 0.620] | 0.595 [0.526, 0.665] | 0.481 [0.377, 0.584] | 0.720 [0.674, 0.769] | 0.652 [0.597, 0.705] |

| model | TP | FN | FP | TN |
|---|---|---|---|---|
| red-edge model (5 features) | 90 | 83 | 33 | 44 |
| one band, chosen on training rows | 86 | 87 | 29 | 48 |
| logistic regression, 204 bands | 103 | 70 | 40 | 37 |

## Leafroll, Chardonnay: negative control

| model | bal_acc | auc | auprc | accuracy | sensitivity | specificity | precision | f1 |
|---|---|---|---|---|---|---|---|---|
| red-edge model (5 features) | 0.518 [0.459, 0.575] | 0.533 [0.463, 0.600] | 0.564 [0.505, 0.630] | 0.520 [0.460, 0.576] | 0.418 [0.328, 0.500] | 0.617 [0.531, 0.696] | 0.510 [0.436, 0.584] | 0.459 [0.381, 0.530] |
| one band, chosen on training rows | 0.532 [0.475, 0.590] | 0.501 [0.430, 0.571] | 0.548 [0.489, 0.612] | 0.536 [0.480, 0.592] | 0.385 [0.303, 0.467] | 0.680 [0.602, 0.758] | 0.534 [0.451, 0.617] | 0.448 [0.368, 0.524] |
| logistic regression, 204 bands | 0.533 [0.473, 0.593] | 0.528 [0.458, 0.599] | 0.482 [0.443, 0.546] | 0.536 [0.476, 0.596] | 0.410 [0.328, 0.492] | 0.656 [0.570, 0.734] | 0.532 [0.453, 0.612] | 0.463 [0.383, 0.538] |

| model | TP | FN | FP | TN |
|---|---|---|---|---|
| red-edge model (5 features) | 51 | 71 | 49 | 79 |
| one band, chosen on training rows | 47 | 75 | 41 | 87 |
| logistic regression, 204 bands | 50 | 72 | 44 | 84 |
