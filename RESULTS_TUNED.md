# Results, set 2: each method tuned per fold on its own validation row

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | tuned methods ready | BA: median (range) |
|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 3 of 88 | 0.907 (0.891–0.908) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 3 of 24 | 0.587 (0.563–0.609) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 3 of 24 | 0.534 (0.531–0.558) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 3 of 24 | 0.422 (0.348–0.496) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 0 of 88 |  |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 3 of 24 | 0.517 (0.498–0.536) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 3 of 24 | 0.554 (0.516–0.563) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 3 of 24 | 0.502 (0.493–0.512) |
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
| small ResNet, attention pool | 204 bands |  | pending (3 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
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
| six-head CNN, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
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
| small ResNet, attention pool | 204 bands |  | pending (6 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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

## Leafroll, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] |
| *logistic regression* | RGB |  | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] |
| CNN, mean pool | 204 bands | F1 14; F2 13; F3 13; F4 12; F5 16 | 0.531 [0.503, 0.558] | 0.573 [0.534, 0.620] |
| CNN, attention pool | 204 bands | F1 14; F2 1; F3 1; F4 12; F5 13 | 0.558 [0.539, 0.578] | 0.577 [0.544, 0.620] |
| small ResNet, mean pool | 204 bands | F1 15; F2 16; F3 2; F4 5; F5 16 | 0.534 [0.506, 0.561] | 0.563 [0.523, 0.622] |
| small ResNet, attention pool | 204 bands |  | pending (6 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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

## Leafroll, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] |
| *logistic regression* | RGB |  | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] |
| CNN, mean pool | 204 bands | F1 8; F2 16; F3 3; F4 15; F5 16 | 0.422 [0.356, 0.497] | 0.090 [0.082, 0.117] |
| CNN, attention pool | 204 bands | F1 2; F2 7; F3 12; F4 16; F5 16 | 0.348 [0.295, 0.402] | 0.085 [0.077, 0.116] |
| small ResNet, mean pool | 204 bands | F1 10; F2 9; F3 2; F4 7; F5 13 | 0.496 [0.423, 0.569] | 0.102 [0.088, 0.137] |
| small ResNet, attention pool | 204 bands |  | pending (5 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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

## Leafroll, pooled, all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |
| CNN, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
| small ResNet, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| small ResNet, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (0 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (0 of 18 settings) |  |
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
| six-head CNN, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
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
| small ResNet, attention pool | 204 bands |  | pending (6 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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

## Red blotch, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] |
| *logistic regression* | RGB |  | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] |
| CNN, mean pool | 204 bands | F1 2; F2 11; F3 18; F4 11; F5 13 | 0.554 [0.499, 0.612] | 0.484 [0.413, 0.564] |
| CNN, attention pool | 204 bands | F1 14; F2 2; F3 10; F4 4; F5 5 | 0.516 [0.464, 0.563] | 0.508 [0.436, 0.587] |
| small ResNet, mean pool | 204 bands | F1 6; F2 1; F3 14; F4 7; F5 12 | 0.563 [0.511, 0.616] | 0.508 [0.438, 0.587] |
| small ResNet, attention pool | 204 bands |  | pending (5 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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

## Red blotch, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] |
| *logistic regression* | RGB |  | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] |
| CNN, mean pool | 204 bands | F1 17; F2 4; F3 5; F4 1; F5 14 | 0.512 [0.464, 0.557] | 0.713 [0.683, 0.756] |
| CNN, attention pool | 204 bands | F1 9; F2 6; F3 12; F4 14; F5 1 | 0.493 [0.444, 0.541] | 0.707 [0.671, 0.759] |
| small ResNet, mean pool | 204 bands | F1 9; F2 16; F3 7; F4 17; F5 15 | 0.502 [0.458, 0.545] | 0.716 [0.687, 0.757] |
| small ResNet, attention pool | 204 bands |  | pending (5 of 18 settings) |  |
| CNN + ECA, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + ECA, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, mean pool | 204 bands |  | pending (1 of 18 settings) |  |
| CNN + CBAM, attention pool | 204 bands |  | pending (1 of 18 settings) |  |
| small ResNet + ECA, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + ECA, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, mean pool | 204 bands |  | pending (2 of 18 settings) |  |
| small ResNet + CBAM, attention pool | 204 bands |  | pending (2 of 18 settings) |  |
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
| six-head CNN, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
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
