# Results, set 2: each method tuned per fold on its own validation row

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | tuned methods ready | BA: median (range) |
|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 12 of 88 | 0.907 (0.891–0.928) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 14 of 24 | 0.580 (0.556–0.609) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 14 of 24 | 0.561 (0.528–0.575) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 14 of 24 | 0.447 (0.348–0.496) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0 of 88 |  |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 14 of 24 | 0.511 (0.483–0.567) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 14 of 24 | 0.554 (0.493–0.627) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 14 of 24 | 0.505 (0.481–0.538) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 3 of 88 | 0.690 (0.682–0.702) |

## Variety (4 classes), all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |
| CNN, mean pool | 204 bands | F1 3; F2 8; F3 10; F4 14; F5 9 | 0.908 [0.898, 0.918] | 0.969 [0.963, 0.974] |
| CNN, attention pool | 204 bands | F1 7; F2 8; F3 3; F4 11; F5 4 | 0.891 [0.879, 0.903] | 0.965 [0.959, 0.971] |
| small ResNet, mean pool | 204 bands | F1 6; F2 8; F3 3; F4 9; F5 4 | 0.907 [0.896, 0.918] | 0.966 [0.961, 0.971] |
| small ResNet, attention pool | 204 bands | F1 5; F2 6; F3 3; F4 2; F5 6 | 0.907 [0.896, 0.918] | 0.974 [0.970, 0.979] |
| CNN + ECA, mean pool | 204 bands | F1 5; F2 10; F3 16; F4 13; F5 15 | 0.899 [0.888, 0.909] | 0.968 [0.963, 0.973] |
| CNN + ECA, attention pool | 204 bands | F1 5; F2 16; F3 2; F4 4; F5 11 | 0.905 [0.894, 0.916] | 0.969 [0.964, 0.973] |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 9; F3 5; F4 7; F5 5 | 0.908 [0.898, 0.917] | 0.978 [0.975, 0.981] |
| CNN + CBAM, attention pool | 204 bands | F1 1; F2 9; F3 5; F4 2; F5 11 | 0.928 [0.919, 0.936] | 0.980 [0.976, 0.983] |
| small ResNet + ECA, mean pool | 204 bands | F1 8; F2 13; F3 14; F4 1; F5 8 | 0.907 [0.895, 0.919] | 0.972 [0.967, 0.977] |
| small ResNet + ECA, attention pool | 204 bands | F1 5; F2 14; F3 2; F4 10; F5 7 | 0.923 [0.913, 0.933] | 0.970 [0.965, 0.973] |
| small ResNet + CBAM, mean pool | 204 bands | F1 11; F2 4; F3 5; F4 3; F5 7 | 0.912 [0.901, 0.924] | 0.976 [0.973, 0.980] |
| small ResNet + CBAM, attention pool | 204 bands | F1 11; F2 2; F3 5; F4 10; F5 6 | 0.910 [0.899, 0.920] | 0.975 [0.972, 0.979] |
| CNN, mean pool | RGB |  | pending (2 of 18 settings) |  |
| CNN, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| six-head CNN, AdamW, LS | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (1 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |

## Leafroll, Baco

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.431 |
| *logistic regression* | 204 bands |  | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] |
| *logistic regression* | RGB |  | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] |
| CNN, mean pool | 204 bands | F1 14; F2 18; F3 15; F4 3; F5 9 | 0.587 [0.558, 0.617] | 0.491 [0.462, 0.545] |
| CNN, attention pool | 204 bands | F1 10; F2 17; F3 8; F4 13; F5 16 | 0.609 [0.577, 0.635] | 0.501 [0.473, 0.547] |
| small ResNet, mean pool | 204 bands | F1 18; F2 8; F3 3; F4 14; F5 5 | 0.563 [0.531, 0.597] | 0.506 [0.474, 0.550] |
| small ResNet, attention pool | 204 bands | F1 18; F2 16; F3 4; F4 8; F5 18 | 0.566 [0.544, 0.588] | 0.481 [0.458, 0.529] |
| CNN + ECA, mean pool | 204 bands | F1 10; F2 15; F3 1; F4 16; F5 7 | 0.582 [0.546, 0.617] | 0.540 [0.500, 0.592] |
| CNN + ECA, attention pool | 204 bands | F1 17; F2 12; F3 8; F4 16; F5 12 | 0.563 [0.536, 0.592] | 0.508 [0.472, 0.560] |
| CNN + CBAM, mean pool | 204 bands | F1 15; F2 9; F3 3; F4 3; F5 10 | 0.595 [0.566, 0.625] | 0.495 [0.465, 0.550] |
| CNN + CBAM, attention pool | 204 bands | F1 15; F2 14; F3 10; F4 1; F5 13 | 0.586 [0.559, 0.615] | 0.462 [0.449, 0.497] |
| small ResNet + ECA, mean pool | 204 bands | F1 18; F2 13; F3 2; F4 8; F5 1 | 0.574 [0.540, 0.608] | 0.497 [0.468, 0.542] |
| small ResNet + ECA, attention pool | 204 bands | F1 13; F2 10; F3 11; F4 13; F5 17 | 0.556 [0.529, 0.586] | 0.493 [0.470, 0.538] |
| small ResNet + CBAM, mean pool | 204 bands | F1 9; F2 17; F3 2; F4 1; F5 12 | 0.585 [0.552, 0.617] | 0.518 [0.484, 0.569] |
| small ResNet + CBAM, attention pool | 204 bands | F1 10; F2 11; F3 7; F4 18; F5 14 | 0.583 [0.553, 0.612] | 0.512 [0.480, 0.560] |
| CNN, mean pool | RGB | F1 14; F2 17; F3 18; F4 15; F5 10 | 0.569 [0.544, 0.596] | 0.496 [0.464, 0.546] |
| CNN, attention pool | RGB | F1 17; F2 17; F3 9; F4 16; F5 15 | 0.578 [0.550, 0.604] | 0.459 [0.438, 0.505] |
| small ResNet, mean pool | RGB |  | pending (14 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (14 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Leafroll, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] |
| *logistic regression* | RGB |  | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] |
| CNN, mean pool | 204 bands | F1 14; F2 13; F3 13; F4 12; F5 16 | 0.531 [0.503, 0.558] | 0.573 [0.534, 0.620] |
| CNN, attention pool | 204 bands | F1 14; F2 1; F3 1; F4 12; F5 13 | 0.558 [0.539, 0.578] | 0.577 [0.544, 0.620] |
| small ResNet, mean pool | 204 bands | F1 15; F2 16; F3 2; F4 5; F5 16 | 0.534 [0.506, 0.561] | 0.563 [0.523, 0.622] |
| small ResNet, attention pool | 204 bands | F1 18; F2 8; F3 4; F4 18; F5 18 | 0.538 [0.519, 0.554] | 0.529 [0.498, 0.588] |
| CNN + ECA, mean pool | 204 bands | F1 13; F2 8; F3 3; F4 5; F5 17 | 0.568 [0.540, 0.596] | 0.577 [0.549, 0.613] |
| CNN + ECA, attention pool | 204 bands | F1 18; F2 9; F3 3; F4 15; F5 11 | 0.560 [0.528, 0.592] | 0.563 [0.529, 0.607] |
| CNN + CBAM, mean pool | 204 bands | F1 14; F2 18; F3 7; F4 18; F5 12 | 0.555 [0.527, 0.583] | 0.547 [0.517, 0.585] |
| CNN + CBAM, attention pool | 204 bands | F1 15; F2 8; F3 2; F4 9; F5 1 | 0.561 [0.537, 0.589] | 0.549 [0.521, 0.593] |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 1; F3 5; F4 18; F5 15 | 0.572 [0.537, 0.604] | 0.569 [0.536, 0.612] |
| small ResNet + ECA, attention pool | 204 bands | F1 15; F2 10; F3 2; F4 5; F5 14 | 0.575 [0.551, 0.595] | 0.573 [0.535, 0.621] |
| small ResNet + CBAM, mean pool | 204 bands | F1 16; F2 17; F3 4; F4 18; F5 17 | 0.563 [0.532, 0.595] | 0.542 [0.514, 0.593] |
| small ResNet + CBAM, attention pool | 204 bands | F1 13; F2 17; F3 3; F4 1; F5 18 | 0.564 [0.532, 0.596] | 0.564 [0.529, 0.606] |
| CNN, mean pool | RGB | F1 13; F2 16; F3 7; F4 6; F5 16 | 0.528 [0.493, 0.561] | 0.578 [0.534, 0.636] |
| CNN, attention pool | RGB | F1 14; F2 15; F3 12; F4 4; F5 15 | 0.575 [0.539, 0.611] | 0.583 [0.541, 0.636] |
| small ResNet, mean pool | RGB |  | pending (13 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (13 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Leafroll, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] |
| *logistic regression* | RGB |  | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] |
| CNN, mean pool | 204 bands | F1 8; F2 16; F3 3; F4 15; F5 16 | 0.422 [0.356, 0.497] | 0.090 [0.082, 0.117] |
| CNN, attention pool | 204 bands | F1 2; F2 7; F3 12; F4 16; F5 16 | 0.348 [0.295, 0.402] | 0.085 [0.077, 0.116] |
| small ResNet, mean pool | 204 bands | F1 10; F2 9; F3 2; F4 7; F5 13 | 0.496 [0.423, 0.569] | 0.102 [0.088, 0.137] |
| small ResNet, attention pool | 204 bands | F1 16; F2 15; F3 11; F4 13; F5 16 | 0.422 [0.370, 0.476] | 0.086 [0.081, 0.104] |
| CNN + ECA, mean pool | 204 bands | F1 4; F2 18; F3 6; F4 14; F5 15 | 0.491 [0.416, 0.557] | 0.112 [0.099, 0.156] |
| CNN + ECA, attention pool | 204 bands | F1 11; F2 10; F3 15; F4 13; F5 16 | 0.477 [0.414, 0.548] | 0.087 [0.080, 0.107] |
| CNN + CBAM, mean pool | 204 bands | F1 11; F2 18; F3 3; F4 13; F5 9 | 0.395 [0.375, 0.413] | 0.109 [0.099, 0.165] |
| CNN + CBAM, attention pool | 204 bands | F1 13; F2 9; F3 2; F4 13; F5 10 | 0.440 [0.418, 0.462] | 0.087 [0.082, 0.106] |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 4; F3 1; F4 9; F5 13 | 0.492 [0.439, 0.542] | 0.095 [0.086, 0.121] |
| small ResNet + ECA, attention pool | 204 bands | F1 12; F2 9; F3 8; F4 2; F5 17 | 0.473 [0.396, 0.561] | 0.125 [0.090, 0.231] |
| small ResNet + CBAM, mean pool | 204 bands | F1 12; F2 3; F3 12; F4 14; F5 18 | 0.448 [0.380, 0.521] | 0.099 [0.084, 0.158] |
| small ResNet + CBAM, attention pool | 204 bands | F1 18; F2 9; F3 8; F4 6; F5 15 | 0.482 [0.413, 0.558] | 0.097 [0.088, 0.127] |
| CNN, mean pool | RGB | F1 15; F2 16; F3 11; F4 16; F5 15 | 0.441 [0.429, 0.454] | 0.083 [0.081, 0.096] |
| CNN, attention pool | RGB | F1 1; F2 14; F3 15; F4 2; F5 15 | 0.446 [0.403, 0.476] | 0.084 [0.083, 0.096] |
| small ResNet, mean pool | RGB |  | pending (13 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (13 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Leafroll, pooled, all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |
| CNN, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN, mean pool | RGB |  | pending (0 of 18 settings) |  |
| CNN, attention pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet, mean pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (0 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (0 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (0 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (0 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (0 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (0 of 18 settings) |  |
| six-head CNN, AdamW, LS | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (1 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |

## Red blotch, Baco

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.544 |
| *logistic regression* | 204 bands |  | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] |
| *logistic regression* | RGB |  | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] |
| CNN, mean pool | 204 bands | F1 15; F2 18; F3 12; F4 1; F5 5 | 0.517 [0.465, 0.572] | 0.543 [0.502, 0.602] |
| CNN, attention pool | 204 bands | F1 11; F2 16; F3 18; F4 18; F5 2 | 0.536 [0.493, 0.582] | 0.569 [0.530, 0.626] |
| small ResNet, mean pool | 204 bands | F1 16; F2 18; F3 3; F4 7; F5 9 | 0.498 [0.451, 0.545] | 0.529 [0.495, 0.584] |
| small ResNet, attention pool | 204 bands | F1 3; F2 12; F3 3; F4 9; F5 13 | 0.567 [0.518, 0.615] | 0.618 [0.571, 0.685] |
| CNN + ECA, mean pool | 204 bands | F1 3; F2 16; F3 11; F4 9; F5 16 | 0.525 [0.475, 0.580] | 0.563 [0.520, 0.620] |
| CNN + ECA, attention pool | 204 bands | F1 2; F2 17; F3 13; F4 10; F5 15 | 0.519 [0.472, 0.568] | 0.539 [0.501, 0.603] |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 3; F3 14; F4 11; F5 7 | 0.525 [0.476, 0.574] | 0.525 [0.494, 0.576] |
| CNN + CBAM, attention pool | 204 bands | F1 3; F2 2; F3 9; F4 18; F5 17 | 0.496 [0.449, 0.544] | 0.547 [0.507, 0.613] |
| small ResNet + ECA, mean pool | 204 bands | F1 9; F2 12; F3 4; F4 12; F5 1 | 0.502 [0.450, 0.553] | 0.546 [0.504, 0.614] |
| small ResNet + ECA, attention pool | 204 bands | F1 17; F2 18; F3 9; F4 9; F5 11 | 0.505 [0.456, 0.554] | 0.572 [0.529, 0.639] |
| small ResNet + CBAM, mean pool | 204 bands | F1 16; F2 14; F3 16; F4 18; F5 3 | 0.508 [0.458, 0.562] | 0.534 [0.497, 0.592] |
| small ResNet + CBAM, attention pool | 204 bands | F1 16; F2 13; F3 2; F4 2; F5 7 | 0.483 [0.437, 0.533] | 0.537 [0.497, 0.603] |
| CNN, mean pool | RGB | F1 16; F2 14; F3 10; F4 10; F5 13 | 0.513 [0.468, 0.562] | 0.595 [0.548, 0.663] |
| CNN, attention pool | RGB | F1 6; F2 9; F3 8; F4 9; F5 11 | 0.507 [0.458, 0.560] | 0.580 [0.536, 0.644] |
| small ResNet, mean pool | RGB |  | pending (13 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (13 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Red blotch, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] |
| *logistic regression* | RGB |  | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] |
| CNN, mean pool | 204 bands | F1 2; F2 11; F3 18; F4 11; F5 13 | 0.554 [0.499, 0.612] | 0.484 [0.413, 0.564] |
| CNN, attention pool | 204 bands | F1 14; F2 2; F3 10; F4 4; F5 5 | 0.516 [0.464, 0.563] | 0.508 [0.436, 0.587] |
| small ResNet, mean pool | 204 bands | F1 6; F2 1; F3 14; F4 7; F5 12 | 0.563 [0.511, 0.616] | 0.508 [0.438, 0.587] |
| small ResNet, attention pool | 204 bands | F1 15; F2 4; F3 9; F4 1; F5 17 | 0.539 [0.489, 0.586] | 0.459 [0.394, 0.536] |
| CNN + ECA, mean pool | 204 bands | F1 11; F2 14; F3 14; F4 13; F5 7 | 0.493 [0.448, 0.537] | 0.477 [0.410, 0.555] |
| CNN + ECA, attention pool | 204 bands | F1 18; F2 9; F3 8; F4 3; F5 5 | 0.554 [0.499, 0.609] | 0.487 [0.416, 0.566] |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 15; F3 16; F4 9; F5 6 | 0.603 [0.551, 0.652] | 0.514 [0.447, 0.593] |
| CNN + CBAM, attention pool | 204 bands | F1 7; F2 10; F3 1; F4 8; F5 15 | 0.580 [0.525, 0.633] | 0.490 [0.422, 0.572] |
| small ResNet + ECA, mean pool | 204 bands | F1 18; F2 6; F3 6; F4 3; F5 14 | 0.551 [0.496, 0.604] | 0.478 [0.408, 0.559] |
| small ResNet + ECA, attention pool | 204 bands | F1 11; F2 9; F3 15; F4 7; F5 16 | 0.526 [0.473, 0.576] | 0.482 [0.412, 0.564] |
| small ResNet + CBAM, mean pool | 204 bands | F1 4; F2 7; F3 3; F4 5; F5 14 | 0.581 [0.532, 0.628] | 0.498 [0.431, 0.573] |
| small ResNet + CBAM, attention pool | 204 bands | F1 7; F2 17; F3 18; F4 9; F5 18 | 0.550 [0.502, 0.596] | 0.492 [0.423, 0.570] |
| CNN, mean pool | RGB | F1 14; F2 15; F3 18; F4 17; F5 2 | 0.586 [0.532, 0.641] | 0.497 [0.425, 0.583] |
| CNN, attention pool | RGB | F1 17; F2 14; F3 16; F4 17; F5 17 | 0.627 [0.580, 0.671] | 0.503 [0.434, 0.585] |
| small ResNet, mean pool | RGB |  | pending (13 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (13 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Red blotch, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] |
| *logistic regression* | RGB |  | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] |
| CNN, mean pool | 204 bands | F1 17; F2 4; F3 5; F4 1; F5 14 | 0.512 [0.464, 0.557] | 0.713 [0.683, 0.756] |
| CNN, attention pool | 204 bands | F1 9; F2 6; F3 12; F4 14; F5 1 | 0.493 [0.444, 0.541] | 0.707 [0.671, 0.759] |
| small ResNet, mean pool | 204 bands | F1 9; F2 16; F3 7; F4 17; F5 15 | 0.502 [0.458, 0.545] | 0.716 [0.687, 0.757] |
| small ResNet, attention pool | 204 bands | F1 17; F2 16; F3 4; F4 8; F5 13 | 0.508 [0.461, 0.552] | 0.740 [0.703, 0.775] |
| CNN + ECA, mean pool | 204 bands | F1 16; F2 6; F3 6; F4 8; F5 17 | 0.500 [0.455, 0.542] | 0.716 [0.685, 0.762] |
| CNN + ECA, attention pool | 204 bands | F1 9; F2 3; F3 10; F4 17; F5 1 | 0.526 [0.481, 0.572] | 0.722 [0.685, 0.767] |
| CNN + CBAM, mean pool | 204 bands | F1 1; F2 12; F3 8; F4 13; F5 7 | 0.497 [0.449, 0.543] | 0.723 [0.690, 0.768] |
| CNN + CBAM, attention pool | 204 bands | F1 17; F2 9; F3 8; F4 8; F5 5 | 0.497 [0.451, 0.541] | 0.721 [0.686, 0.765] |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 14; F3 6; F4 9; F5 14 | 0.538 [0.490, 0.582] | 0.749 [0.710, 0.793] |
| small ResNet + ECA, attention pool | 204 bands | F1 15; F2 12; F3 4; F4 1; F5 15 | 0.481 [0.435, 0.524] | 0.707 [0.675, 0.752] |
| small ResNet + CBAM, mean pool | 204 bands | F1 13; F2 16; F3 15; F4 11; F5 1 | 0.530 [0.484, 0.573] | 0.729 [0.699, 0.773] |
| small ResNet + CBAM, attention pool | 204 bands | F1 16; F2 18; F3 17; F4 18; F5 17 | 0.525 [0.479, 0.570] | 0.718 [0.684, 0.767] |
| CNN, mean pool | RGB | F1 16; F2 14; F3 10; F4 1; F5 16 | 0.510 [0.456, 0.565] | 0.748 [0.708, 0.787] |
| CNN, attention pool | RGB | F1 14; F2 17; F3 6; F4 3; F5 13 | 0.497 [0.448, 0.547] | 0.731 [0.695, 0.770] |
| small ResNet, mean pool | RGB |  | pending (13 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (13 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |

## Red blotch, pooled, all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
| *logistic regression* | RGB |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
| *variety-only rule* |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |
| CNN, mean pool | 204 bands | F1 14; F2 4; F3 18; F4 18; F5 3 | 0.682 [0.663, 0.700] | 0.833 [0.823, 0.844] |
| CNN, attention pool | 204 bands |  | pending (8 of 18 settings) |  |
| small ResNet, mean pool | 204 bands | F1 18; F2 4; F3 8; F4 6; F5 9 | 0.690 [0.671, 0.708] | 0.840 [0.829, 0.851] |
| small ResNet, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands | F1 15; F2 14; F3 12; F4 2; F5 4 | 0.702 [0.684, 0.719] | 0.846 [0.837, 0.857] |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, attention pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, mean pool | RGB |  | pending (1 of 18 settings) |  |
| small ResNet + CBAM, attention pool | RGB |  | pending (1 of 18 settings) |  |
| six-head CNN, AdamW, LS | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (1 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, LS | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, LS | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB |  | pending (0 of 5 settings) |  |
