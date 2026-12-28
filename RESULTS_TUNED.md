# Results, set 2: each method tuned per fold on its own validation row

## Score per task

| task | chance | variety-only rule | logistic regression (204 bands) | tuned methods ready | BA: median (range) |
|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 36 of 88 | 0.891 (0.827–0.916) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 24 of 24 | 0.536 (0.469–0.584) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 24 of 24 | 0.546 (0.533–0.572) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 24 of 24 | 0.444 (0.397–0.477) |
| [Leafroll, pooled, all 998 leaves](#leafroll-pooled-all-998-leaves) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 36 of 88 | 0.701 (0.677–0.756) |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 24 of 24 | 0.519 (0.489–0.542) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 24 of 24 | 0.574 (0.519–0.614) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 24 of 24 | 0.511 (0.498–0.539) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 36 of 88 | 0.675 (0.663–0.691) |

## Variety (4 classes), all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  | 0.885 | 0.963 |
| *logistic regression* | RGB |  | 0.675 | 0.693 |
| CNN, mean pool | 204 bands | F1 3; F2 8; F3 10; F4 14; F5 9 | 0.895 ± 0.009 | 0.959 ± 0.012 |
| CNN, attention pool | 204 bands | F1 7; F2 8; F3 3; F4 11; F5 4 | 0.881 ± 0.012 | 0.954 ± 0.008 |
| small ResNet, mean pool | 204 bands | F1 6; F2 8; F3 3; F4 9; F5 4 | 0.895 ± 0.018 | 0.945 ± 0.011 |
| small ResNet, attention pool | 204 bands | F1 5; F2 6; F3 3; F4 2; F5 6 | 0.895 ± 0.018 | 0.963 ± 0.008 |
| CNN + ECA, mean pool | 204 bands | F1 5; F2 10; F3 16; F4 13; F5 15 | 0.884 ± 0.015 | 0.960 ± 0.008 |
| CNN + ECA, attention pool | 204 bands | F1 5; F2 16; F3 2; F4 4; F5 11 | 0.882 ± 0.023 | 0.959 ± 0.007 |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 9; F3 5; F4 7; F5 5 | 0.913 ± 0.017 | 0.972 ± 0.008 |
| CNN + CBAM, attention pool | 204 bands | F1 1; F2 9; F3 5; F4 2; F5 11 | 0.903 ± 0.022 | 0.967 ± 0.007 |
| small ResNet + ECA, mean pool | 204 bands | F1 8; F2 13; F3 14; F4 1; F5 8 | 0.898 ± 0.023 | 0.949 ± 0.022 |
| small ResNet + ECA, attention pool | 204 bands | F1 5; F2 14; F3 2; F4 10; F5 7 | 0.910 ± 0.017 | 0.961 ± 0.007 |
| small ResNet + CBAM, mean pool | 204 bands | F1 11; F2 4; F3 5; F4 3; F5 7 | 0.895 ± 0.010 | 0.967 ± 0.011 |
| small ResNet + CBAM, attention pool | 204 bands | F1 11; F2 2; F3 5; F4 10; F5 6 | 0.899 ± 0.021 | 0.968 ± 0.011 |
| CNN, mean pool | RGB | F1 13; F2 10; F3 13; F4 2; F5 13 | 0.905 ± 0.014 | 0.965 ± 0.009 |
| CNN, attention pool | RGB | F1 10; F2 9; F3 14; F4 3; F5 13 | 0.877 ± 0.014 | 0.942 ± 0.010 |
| small ResNet, mean pool | RGB | F1 4; F2 4; F3 6; F4 6; F5 5 | 0.912 ± 0.019 | 0.968 ± 0.010 |
| small ResNet, attention pool | RGB | F1 3; F2 4; F3 13; F4 5; F5 4 | 0.889 ± 0.027 | 0.954 ± 0.015 |
| CNN + ECA, mean pool | RGB | F1 13; F2 14; F3 16; F4 13; F5 16 | 0.916 ± 0.013 | 0.969 ± 0.009 |
| CNN + ECA, attention pool | RGB | F1 16; F2 15; F3 15; F4 16; F5 16 | 0.898 ± 0.011 | 0.950 ± 0.013 |
| CNN + CBAM, mean pool | RGB | F1 9; F2 8; F3 10; F4 8; F5 13 | 0.915 ± 0.013 | 0.966 ± 0.008 |
| CNN + CBAM, attention pool | RGB | F1 9; F2 4; F3 5; F4 15; F5 13 | 0.913 ± 0.005 | 0.962 ± 0.010 |
| small ResNet + ECA, mean pool | RGB | F1 14; F2 8; F3 8; F4 8; F5 13 | 0.902 ± 0.018 | 0.965 ± 0.011 |
| small ResNet + ECA, attention pool | RGB | F1 18; F2 2; F3 15; F4 15; F5 13 | 0.890 ± 0.009 | 0.954 ± 0.009 |
| small ResNet + CBAM, mean pool | RGB | F1 2; F2 4; F3 4; F4 6; F5 1 | 0.893 ± 0.013 | 0.959 ± 0.009 |
| small ResNet + CBAM, attention pool | RGB | F1 6; F2 4; F3 8; F4 8; F5 2 | 0.907 ± 0.017 | 0.963 ± 0.006 |
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.888 ± 0.014 | 0.958 ± 0.009 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.869 ± 0.012 | 0.938 ± 0.018 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.861 ± 0.035 | 0.928 ± 0.026 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.830 ± 0.038 | 0.907 ± 0.031 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.867 ± 0.027 | 0.935 ± 0.013 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.838 ± 0.017 | 0.921 ± 0.019 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.871 ± 0.031 | 0.938 ± 0.026 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.885 ± 0.015 | 0.954 ± 0.018 |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.889 ± 0.009 | 0.939 ± 0.002 |
| six-head CNN, AdamW, MGDA | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (2 of 3 settings) |  |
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
| six-head small ResNet, SGD, LS | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.827 ± 0.018 | 0.920 ± 0.015 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.864 ± 0.014 | 0.932 ± 0.012 |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.886 ± 0.013 | 0.947 ± 0.011 |

## Leafroll, Baco

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.431 |
| *logistic regression* | 204 bands |  | 0.438 | 0.424 |
| *logistic regression* | RGB |  | 0.427 | 0.406 |
| CNN, mean pool | 204 bands | F1 14; F2 18; F3 15; F4 3; F5 9 | 0.529 ± 0.056 | 0.501 ± 0.019 |
| CNN, attention pool | 204 bands | F1 10; F2 17; F3 8; F4 13; F5 16 | 0.567 ± 0.050 | 0.496 ± 0.022 |
| small ResNet, mean pool | 204 bands | F1 18; F2 8; F3 3; F4 14; F5 5 | 0.547 ± 0.025 | 0.491 ± 0.024 |
| small ResNet, attention pool | 204 bands | F1 18; F2 16; F3 4; F4 8; F5 18 | 0.562 ± 0.016 | 0.489 ± 0.019 |
| CNN + ECA, mean pool | 204 bands | F1 10; F2 15; F3 1; F4 16; F5 7 | 0.584 ± 0.014 | 0.524 ± 0.022 |
| CNN + ECA, attention pool | 204 bands | F1 17; F2 12; F3 8; F4 16; F5 12 | 0.539 ± 0.039 | 0.495 ± 0.026 |
| CNN + CBAM, mean pool | 204 bands | F1 15; F2 9; F3 3; F4 3; F5 10 | 0.572 ± 0.022 | 0.492 ± 0.031 |
| CNN + CBAM, attention pool | 204 bands | F1 15; F2 14; F3 10; F4 1; F5 13 | 0.568 ± 0.063 | 0.484 ± 0.043 |
| small ResNet + ECA, mean pool | 204 bands | F1 18; F2 13; F3 2; F4 8; F5 1 | 0.537 ± 0.029 | 0.492 ± 0.017 |
| small ResNet + ECA, attention pool | 204 bands | F1 13; F2 10; F3 11; F4 13; F5 17 | 0.560 ± 0.038 | 0.501 ± 0.028 |
| small ResNet + CBAM, mean pool | 204 bands | F1 9; F2 17; F3 2; F4 1; F5 12 | 0.562 ± 0.050 | 0.508 ± 0.020 |
| small ResNet + CBAM, attention pool | 204 bands | F1 10; F2 11; F3 7; F4 18; F5 14 | 0.581 ± 0.026 | 0.498 ± 0.003 |
| CNN, mean pool | RGB | F1 14; F2 17; F3 18; F4 15; F5 10 | 0.522 ± 0.068 | 0.473 ± 0.061 |
| CNN, attention pool | RGB | F1 17; F2 17; F3 9; F4 16; F5 15 | 0.535 ± 0.061 | 0.471 ± 0.055 |
| small ResNet, mean pool | RGB | F1 16; F2 18; F3 9; F4 8; F5 17 | 0.504 ± 0.031 | 0.457 ± 0.016 |
| small ResNet, attention pool | RGB | F1 13; F2 13; F3 11; F4 18; F5 10 | 0.536 ± 0.041 | 0.464 ± 0.020 |
| CNN + ECA, mean pool | RGB | F1 13; F2 1; F3 18; F4 18; F5 17 | 0.520 ± 0.022 | 0.449 ± 0.032 |
| CNN + ECA, attention pool | RGB | F1 8; F2 13; F3 16; F4 17; F5 8 | 0.469 ± 0.066 | 0.424 ± 0.053 |
| CNN + CBAM, mean pool | RGB | F1 15; F2 1; F3 4; F4 17; F5 16 | 0.517 ± 0.060 | 0.447 ± 0.035 |
| CNN + CBAM, attention pool | RGB | F1 16; F2 15; F3 10; F4 15; F5 1 | 0.527 ± 0.055 | 0.435 ± 0.043 |
| small ResNet + ECA, mean pool | RGB | F1 6; F2 13; F3 13; F4 10; F5 17 | 0.535 ± 0.031 | 0.447 ± 0.015 |
| small ResNet + ECA, attention pool | RGB | F1 13; F2 17; F3 8; F4 8; F5 16 | 0.527 ± 0.029 | 0.486 ± 0.026 |
| small ResNet + CBAM, mean pool | RGB | F1 6; F2 16; F3 8; F4 6; F5 12 | 0.530 ± 0.019 | 0.471 ± 0.024 |
| small ResNet + CBAM, attention pool | RGB | F1 13; F2 7; F3 8; F4 16; F5 17 | 0.506 ± 0.033 | 0.465 ± 0.032 |

## Leafroll, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.488 |
| *logistic regression* | 204 bands |  | 0.533 | 0.482 |
| *logistic regression* | RGB |  | 0.491 | 0.498 |
| CNN, mean pool | 204 bands | F1 14; F2 13; F3 13; F4 12; F5 16 | 0.537 ± 0.029 | 0.549 ± 0.046 |
| CNN, attention pool | 204 bands | F1 14; F2 1; F3 1; F4 12; F5 13 | 0.546 ± 0.028 | 0.567 ± 0.015 |
| small ResNet, mean pool | 204 bands | F1 15; F2 16; F3 2; F4 5; F5 16 | 0.533 ± 0.029 | 0.554 ± 0.030 |
| small ResNet, attention pool | 204 bands | F1 18; F2 8; F3 4; F4 18; F5 18 | 0.543 ± 0.011 | 0.533 ± 0.025 |
| CNN + ECA, mean pool | 204 bands | F1 13; F2 8; F3 3; F4 5; F5 17 | 0.554 ± 0.024 | 0.563 ± 0.024 |
| CNN + ECA, attention pool | 204 bands | F1 18; F2 9; F3 3; F4 15; F5 11 | 0.538 ± 0.023 | 0.552 ± 0.035 |
| CNN + CBAM, mean pool | 204 bands | F1 14; F2 18; F3 7; F4 18; F5 12 | 0.542 ± 0.022 | 0.536 ± 0.015 |
| CNN + CBAM, attention pool | 204 bands | F1 15; F2 8; F3 2; F4 9; F5 1 | 0.560 ± 0.014 | 0.557 ± 0.018 |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 1; F3 5; F4 18; F5 15 | 0.551 ± 0.022 | 0.561 ± 0.014 |
| small ResNet + ECA, attention pool | 204 bands | F1 15; F2 10; F3 2; F4 5; F5 14 | 0.568 ± 0.019 | 0.565 ± 0.019 |
| small ResNet + CBAM, mean pool | 204 bands | F1 16; F2 17; F3 4; F4 18; F5 17 | 0.552 ± 0.024 | 0.544 ± 0.031 |
| small ResNet + CBAM, attention pool | 204 bands | F1 13; F2 17; F3 3; F4 1; F5 18 | 0.544 ± 0.013 | 0.545 ± 0.031 |
| CNN, mean pool | RGB | F1 13; F2 16; F3 7; F4 6; F5 16 | 0.546 ± 0.030 | 0.549 ± 0.034 |
| CNN, attention pool | RGB | F1 14; F2 15; F3 12; F4 4; F5 15 | 0.560 ± 0.027 | 0.564 ± 0.035 |
| small ResNet, mean pool | RGB | F1 13; F2 11; F3 9; F4 4; F5 7 | 0.565 ± 0.017 | 0.544 ± 0.024 |
| small ResNet, attention pool | RGB | F1 4; F2 3; F3 10; F4 3; F5 8 | 0.563 ± 0.033 | 0.560 ± 0.054 |
| CNN + ECA, mean pool | RGB | F1 16; F2 16; F3 13; F4 2; F5 18 | 0.562 ± 0.028 | 0.557 ± 0.015 |
| CNN + ECA, attention pool | RGB | F1 15; F2 16; F3 11; F4 4; F5 10 | 0.539 ± 0.024 | 0.528 ± 0.031 |
| CNN + CBAM, mean pool | RGB | F1 17; F2 15; F3 17; F4 8; F5 11 | 0.546 ± 0.033 | 0.536 ± 0.025 |
| CNN + CBAM, attention pool | RGB | F1 11; F2 16; F3 6; F4 9; F5 16 | 0.545 ± 0.025 | 0.536 ± 0.026 |
| small ResNet + ECA, mean pool | RGB | F1 15; F2 8; F3 8; F4 6; F5 16 | 0.536 ± 0.017 | 0.558 ± 0.030 |
| small ResNet + ECA, attention pool | RGB | F1 6; F2 11; F3 15; F4 5; F5 6 | 0.572 ± 0.013 | 0.564 ± 0.035 |
| small ResNet + CBAM, mean pool | RGB | F1 14; F2 8; F3 11; F4 4; F5 12 | 0.555 ± 0.035 | 0.528 ± 0.047 |
| small ResNet + CBAM, attention pool | RGB | F1 4; F2 17; F3 7; F4 2; F5 2 | 0.544 ± 0.024 | 0.545 ± 0.036 |

## Leafroll, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.104 |
| *logistic regression* | 204 bands |  | 0.457 | 0.115 |
| *logistic regression* | RGB |  | 0.422 | 0.100 |
| CNN, mean pool | 204 bands | F1 8; F2 16; F3 3; F4 15; F5 16 | 0.448 ± 0.060 | 0.105 ± 0.012 |
| CNN, attention pool | 204 bands | F1 2; F2 7; F3 12; F4 16; F5 16 | 0.444 ± 0.038 | 0.094 ± 0.016 |
| small ResNet, mean pool | 204 bands | F1 10; F2 9; F3 2; F4 7; F5 13 | 0.476 ± 0.066 | 0.110 ± 0.021 |
| small ResNet, attention pool | 204 bands | F1 16; F2 15; F3 11; F4 13; F5 16 | 0.436 ± 0.024 | 0.089 ± 0.005 |
| CNN + ECA, mean pool | 204 bands | F1 4; F2 18; F3 6; F4 14; F5 15 | 0.477 ± 0.008 | 0.115 ± 0.016 |
| CNN + ECA, attention pool | 204 bands | F1 11; F2 10; F3 15; F4 13; F5 16 | 0.443 ± 0.044 | 0.099 ± 0.021 |
| CNN + CBAM, mean pool | 204 bands | F1 11; F2 18; F3 3; F4 13; F5 9 | 0.420 ± 0.024 | 0.107 ± 0.019 |
| CNN + CBAM, attention pool | 204 bands | F1 13; F2 9; F3 2; F4 13; F5 10 | 0.419 ± 0.027 | 0.100 ± 0.020 |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 4; F3 1; F4 9; F5 13 | 0.451 ± 0.021 | 0.096 ± 0.006 |
| small ResNet + ECA, attention pool | 204 bands | F1 12; F2 9; F3 8; F4 2; F5 17 | 0.455 ± 0.053 | 0.131 ± 0.046 |
| small ResNet + CBAM, mean pool | 204 bands | F1 12; F2 3; F3 12; F4 14; F5 18 | 0.443 ± 0.059 | 0.116 ± 0.022 |
| small ResNet + CBAM, attention pool | 204 bands | F1 18; F2 9; F3 8; F4 6; F5 15 | 0.458 ± 0.058 | 0.105 ± 0.017 |
| CNN, mean pool | RGB | F1 15; F2 16; F3 11; F4 16; F5 15 | 0.452 ± 0.051 | 0.090 ± 0.010 |
| CNN, attention pool | RGB | F1 1; F2 14; F3 15; F4 2; F5 15 | 0.397 ± 0.038 | 0.087 ± 0.007 |
| small ResNet, mean pool | RGB | F1 12; F2 18; F3 6; F4 12; F5 16 | 0.417 ± 0.025 | 0.088 ± 0.008 |
| small ResNet, attention pool | RGB | F1 14; F2 18; F3 7; F4 6; F5 18 | 0.408 ± 0.025 | 0.103 ± 0.024 |
| CNN + ECA, mean pool | RGB | F1 17; F2 9; F3 11; F4 16; F5 14 | 0.447 ± 0.036 | 0.101 ± 0.019 |
| CNN + ECA, attention pool | RGB | F1 16; F2 16; F3 10; F4 13; F5 18 | 0.411 ± 0.036 | 0.089 ± 0.016 |
| CNN + CBAM, mean pool | RGB | F1 16; F2 9; F3 16; F4 8; F5 14 | 0.471 ± 0.061 | 0.103 ± 0.015 |
| CNN + CBAM, attention pool | RGB | F1 14; F2 9; F3 16; F4 12; F5 17 | 0.428 ± 0.042 | 0.112 ± 0.021 |
| small ResNet + ECA, mean pool | RGB | F1 13; F2 14; F3 17; F4 1; F5 16 | 0.455 ± 0.058 | 0.101 ± 0.022 |
| small ResNet + ECA, attention pool | RGB | F1 18; F2 16; F3 1; F4 8; F5 18 | 0.436 ± 0.046 | 0.112 ± 0.035 |
| small ResNet + CBAM, mean pool | RGB | F1 10; F2 16; F3 17; F4 5; F5 17 | 0.438 ± 0.050 | 0.089 ± 0.006 |
| small ResNet + CBAM, attention pool | RGB | F1 6; F2 12; F3 13; F4 3; F5 5 | 0.460 ± 0.066 | 0.109 ± 0.018 |

## Leafroll, pooled, all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  | 0.711 | 0.377 |
| *logistic regression* | RGB |  | 0.637 | 0.365 |
| *variety-only rule* |  |  | 0.766 | 0.416 |
| CNN, mean pool | 204 bands | F1 17; F2 13; F3 18; F4 7; F5 8 | 0.704 ± 0.024 | 0.426 ± 0.023 |
| CNN, attention pool | 204 bands | F1 18; F2 11; F3 18; F4 7; F5 4 | 0.715 ± 0.031 | 0.419 ± 0.012 |
| small ResNet, mean pool | 204 bands | F1 11; F2 8; F3 14; F4 7; F5 11 | 0.692 ± 0.012 | 0.416 ± 0.030 |
| small ResNet, attention pool | 204 bands | F1 15; F2 18; F3 17; F4 7; F5 9 | 0.698 ± 0.012 | 0.429 ± 0.028 |
| CNN + ECA, mean pool | 204 bands | F1 16; F2 17; F3 11; F4 4; F5 2 | 0.700 ± 0.022 | 0.442 ± 0.019 |
| CNN + ECA, attention pool | 204 bands | F1 10; F2 13; F3 14; F4 4; F5 2 | 0.700 ± 0.007 | 0.424 ± 0.042 |
| CNN + CBAM, mean pool | 204 bands | F1 18; F2 13; F3 4; F4 7; F5 11 | 0.712 ± 0.030 | 0.435 ± 0.022 |
| CNN + CBAM, attention pool | 204 bands | F1 14; F2 15; F3 17; F4 6; F5 8 | 0.712 ± 0.039 | 0.433 ± 0.048 |
| small ResNet + ECA, mean pool | 204 bands | F1 17; F2 13; F3 14; F4 5; F5 5 | 0.678 ± 0.026 | 0.423 ± 0.029 |
| small ResNet + ECA, attention pool | 204 bands | F1 10; F2 17; F3 13; F4 7; F5 1 | 0.706 ± 0.017 | 0.449 ± 0.041 |
| small ResNet + CBAM, mean pool | 204 bands | F1 14; F2 7; F3 10; F4 9; F5 7 | 0.701 ± 0.020 | 0.433 ± 0.027 |
| small ResNet + CBAM, attention pool | 204 bands | F1 5; F2 17; F3 17; F4 1; F5 8 | 0.693 ± 0.016 | 0.435 ± 0.024 |
| CNN, mean pool | RGB | F1 17; F2 17; F3 17; F4 3; F5 4 | 0.682 ± 0.015 | 0.408 ± 0.014 |
| CNN, attention pool | RGB | F1 8; F2 11; F3 18; F4 17; F5 5 | 0.691 ± 0.017 | 0.395 ± 0.027 |
| small ResNet, mean pool | RGB | F1 7; F2 11; F3 16; F4 2; F5 2 | 0.686 ± 0.008 | 0.400 ± 0.024 |
| small ResNet, attention pool | RGB | F1 15; F2 17; F3 14; F4 16; F5 6 | 0.677 ± 0.018 | 0.405 ± 0.024 |
| CNN + ECA, mean pool | RGB | F1 8; F2 11; F3 16; F4 2; F5 8 | 0.678 ± 0.010 | 0.402 ± 0.006 |
| CNN + ECA, attention pool | RGB | F1 14; F2 6; F3 18; F4 1; F5 2 | 0.679 ± 0.024 | 0.366 ± 0.010 |
| CNN + CBAM, mean pool | RGB | F1 17; F2 15; F3 15; F4 8; F5 7 | 0.694 ± 0.019 | 0.404 ± 0.029 |
| CNN + CBAM, attention pool | RGB | F1 15; F2 1; F3 16; F4 11; F5 2 | 0.697 ± 0.018 | 0.390 ± 0.029 |
| small ResNet + ECA, mean pool | RGB | F1 14; F2 16; F3 18; F4 7; F5 8 | 0.694 ± 0.013 | 0.402 ± 0.010 |
| small ResNet + ECA, attention pool | RGB | F1 15; F2 18; F3 13; F4 13; F5 4 | 0.694 ± 0.008 | 0.398 ± 0.010 |
| small ResNet + CBAM, mean pool | RGB | F1 8; F2 17; F3 13; F4 17; F5 2 | 0.694 ± 0.010 | 0.392 ± 0.015 |
| small ResNet + CBAM, attention pool | RGB | F1 4; F2 11; F3 16; F4 1; F5 4 | 0.702 ± 0.008 | 0.395 ± 0.038 |
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.756 ± 0.008 | 0.443 ± 0.031 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.733 ± 0.017 | 0.441 ± 0.033 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.731 ± 0.010 | 0.400 ± 0.015 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.729 ± 0.014 | 0.415 ± 0.028 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.735 ± 0.009 | 0.426 ± 0.028 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.719 ± 0.024 | 0.428 ± 0.038 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.748 ± 0.009 | 0.445 ± 0.045 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.749 ± 0.015 | 0.445 ± 0.031 |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.729 ± 0.009 | 0.380 ± 0.010 |
| six-head CNN, AdamW, MGDA | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (2 of 3 settings) |  |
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
| six-head small ResNet, SGD, LS | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.688 ± 0.016 | 0.418 ± 0.050 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.704 ± 0.015 | 0.386 ± 0.013 |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.713 ± 0.010 | 0.387 ± 0.019 |

## Red blotch, Baco

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.544 |
| *logistic regression* | 204 bands |  | 0.548 | 0.547 |
| *logistic regression* | RGB |  | 0.559 | 0.548 |
| CNN, mean pool | 204 bands | F1 15; F2 18; F3 12; F4 1; F5 5 | 0.497 ± 0.024 | 0.541 ± 0.012 |
| CNN, attention pool | 204 bands | F1 11; F2 16; F3 18; F4 18; F5 2 | 0.519 ± 0.016 | 0.560 ± 0.012 |
| small ResNet, mean pool | 204 bands | F1 16; F2 18; F3 3; F4 7; F5 9 | 0.512 ± 0.015 | 0.538 ± 0.017 |
| small ResNet, attention pool | 204 bands | F1 3; F2 12; F3 3; F4 9; F5 13 | 0.529 ± 0.016 | 0.591 ± 0.010 |
| CNN + ECA, mean pool | 204 bands | F1 3; F2 16; F3 11; F4 9; F5 16 | 0.497 ± 0.016 | 0.561 ± 0.032 |
| CNN + ECA, attention pool | 204 bands | F1 2; F2 17; F3 13; F4 10; F5 15 | 0.509 ± 0.011 | 0.553 ± 0.017 |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 3; F3 14; F4 11; F5 7 | 0.525 ± 0.017 | 0.552 ± 0.017 |
| CNN + CBAM, attention pool | 204 bands | F1 3; F2 2; F3 9; F4 18; F5 17 | 0.518 ± 0.026 | 0.547 ± 0.025 |
| small ResNet + ECA, mean pool | 204 bands | F1 9; F2 12; F3 4; F4 12; F5 1 | 0.506 ± 0.030 | 0.553 ± 0.018 |
| small ResNet + ECA, attention pool | 204 bands | F1 17; F2 18; F3 9; F4 9; F5 11 | 0.525 ± 0.011 | 0.573 ± 0.028 |
| small ResNet + CBAM, mean pool | 204 bands | F1 16; F2 14; F3 16; F4 18; F5 3 | 0.496 ± 0.003 | 0.544 ± 0.014 |
| small ResNet + CBAM, attention pool | 204 bands | F1 16; F2 13; F3 2; F4 2; F5 7 | 0.508 ± 0.023 | 0.536 ± 0.025 |
| CNN, mean pool | RGB | F1 16; F2 14; F3 10; F4 10; F5 13 | 0.527 ± 0.019 | 0.592 ± 0.036 |
| CNN, attention pool | RGB | F1 6; F2 9; F3 8; F4 9; F5 11 | 0.512 ± 0.019 | 0.575 ± 0.033 |
| small ResNet, mean pool | RGB | F1 9; F2 6; F3 2; F4 16; F5 13 | 0.538 ± 0.017 | 0.607 ± 0.020 |
| small ResNet, attention pool | RGB | F1 4; F2 6; F3 3; F4 7; F5 6 | 0.538 ± 0.017 | 0.604 ± 0.027 |
| CNN + ECA, mean pool | RGB | F1 8; F2 1; F3 17; F4 6; F5 13 | 0.521 ± 0.013 | 0.592 ± 0.019 |
| CNN + ECA, attention pool | RGB | F1 1; F2 1; F3 17; F4 14; F5 15 | 0.518 ± 0.013 | 0.582 ± 0.028 |
| CNN + CBAM, mean pool | RGB | F1 4; F2 6; F3 8; F4 1; F5 3 | 0.489 ± 0.019 | 0.553 ± 0.031 |
| CNN + CBAM, attention pool | RGB | F1 2; F2 2; F3 9; F4 13; F5 16 | 0.535 ± 0.015 | 0.599 ± 0.015 |
| small ResNet + ECA, mean pool | RGB | F1 14; F2 12; F3 7; F4 7; F5 9 | 0.528 ± 0.015 | 0.598 ± 0.008 |
| small ResNet + ECA, attention pool | RGB | F1 4; F2 7; F3 7; F4 12; F5 11 | 0.542 ± 0.027 | 0.588 ± 0.018 |
| small ResNet + CBAM, mean pool | RGB | F1 4; F2 18; F3 5; F4 6; F5 10 | 0.528 ± 0.013 | 0.596 ± 0.016 |
| small ResNet + CBAM, attention pool | RGB | F1 3; F2 16; F3 2; F4 7; F5 13 | 0.518 ± 0.011 | 0.572 ± 0.021 |

## Red blotch, Chardonnay

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.352 |
| *logistic regression* | 204 bands |  | 0.597 | 0.467 |
| *logistic regression* | RGB |  | 0.634 | 0.484 |
| CNN, mean pool | 204 bands | F1 2; F2 11; F3 18; F4 11; F5 13 | 0.529 ± 0.020 | 0.468 ± 0.020 |
| CNN, attention pool | 204 bands | F1 14; F2 2; F3 10; F4 4; F5 5 | 0.553 ± 0.035 | 0.474 ± 0.032 |
| small ResNet, mean pool | 204 bands | F1 6; F2 1; F3 14; F4 7; F5 12 | 0.573 ± 0.027 | 0.488 ± 0.036 |
| small ResNet, attention pool | 204 bands | F1 15; F2 4; F3 9; F4 1; F5 17 | 0.544 ± 0.054 | 0.454 ± 0.028 |
| CNN + ECA, mean pool | 204 bands | F1 11; F2 14; F3 14; F4 13; F5 7 | 0.519 ± 0.046 | 0.455 ± 0.027 |
| CNN + ECA, attention pool | 204 bands | F1 18; F2 9; F3 8; F4 3; F5 5 | 0.536 ± 0.035 | 0.468 ± 0.017 |
| CNN + CBAM, mean pool | 204 bands | F1 7; F2 15; F3 16; F4 9; F5 6 | 0.584 ± 0.014 | 0.492 ± 0.015 |
| CNN + CBAM, attention pool | 204 bands | F1 7; F2 10; F3 1; F4 8; F5 15 | 0.551 ± 0.045 | 0.469 ± 0.047 |
| small ResNet + ECA, mean pool | 204 bands | F1 18; F2 6; F3 6; F4 3; F5 14 | 0.526 ± 0.052 | 0.467 ± 0.014 |
| small ResNet + ECA, attention pool | 204 bands | F1 11; F2 9; F3 15; F4 7; F5 16 | 0.530 ± 0.041 | 0.457 ± 0.070 |
| small ResNet + CBAM, mean pool | 204 bands | F1 4; F2 7; F3 3; F4 5; F5 14 | 0.537 ± 0.040 | 0.483 ± 0.015 |
| small ResNet + CBAM, attention pool | 204 bands | F1 7; F2 17; F3 18; F4 9; F5 18 | 0.532 ± 0.011 | 0.469 ± 0.025 |
| CNN, mean pool | RGB | F1 14; F2 15; F3 18; F4 17; F5 2 | 0.589 ± 0.037 | 0.496 ± 0.011 |
| CNN, attention pool | RGB | F1 17; F2 14; F3 16; F4 17; F5 17 | 0.599 ± 0.030 | 0.490 ± 0.016 |
| small ResNet, mean pool | RGB | F1 11; F2 2; F3 16; F4 13; F5 14 | 0.595 ± 0.017 | 0.501 ± 0.013 |
| small ResNet, attention pool | RGB | F1 16; F2 10; F3 15; F4 17; F5 18 | 0.607 ± 0.024 | 0.488 ± 0.016 |
| CNN + ECA, mean pool | RGB | F1 17; F2 17; F3 18; F4 18; F5 11 | 0.614 ± 0.024 | 0.500 ± 0.020 |
| CNN + ECA, attention pool | RGB | F1 13; F2 16; F3 14; F4 17; F5 18 | 0.598 ± 0.029 | 0.494 ± 0.017 |
| CNN + CBAM, mean pool | RGB | F1 15; F2 12; F3 9; F4 13; F5 13 | 0.567 ± 0.056 | 0.458 ± 0.038 |
| CNN + CBAM, attention pool | RGB | F1 14; F2 15; F3 16; F4 17; F5 17 | 0.588 ± 0.044 | 0.487 ± 0.029 |
| small ResNet + ECA, mean pool | RGB | F1 10; F2 4; F3 14; F4 13; F5 14 | 0.586 ± 0.038 | 0.485 ± 0.025 |
| small ResNet + ECA, attention pool | RGB | F1 10; F2 8; F3 17; F4 14; F5 16 | 0.599 ± 0.009 | 0.475 ± 0.012 |
| small ResNet + CBAM, mean pool | RGB | F1 8; F2 18; F3 16; F4 10; F5 17 | 0.574 ± 0.045 | 0.487 ± 0.041 |
| small ResNet + CBAM, attention pool | RGB | F1 13; F2 4; F3 18; F4 13; F5 14 | 0.576 ± 0.030 | 0.483 ± 0.021 |

## Red blotch, Vidal

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.692 |
| *logistic regression* | 204 bands |  | 0.538 | 0.745 |
| *logistic regression* | RGB |  | 0.528 | 0.793 |
| CNN, mean pool | 204 bands | F1 17; F2 4; F3 5; F4 1; F5 14 | 0.499 ± 0.026 | 0.709 ± 0.016 |
| CNN, attention pool | 204 bands | F1 9; F2 6; F3 12; F4 14; F5 1 | 0.509 ± 0.037 | 0.707 ± 0.024 |
| small ResNet, mean pool | 204 bands | F1 9; F2 16; F3 7; F4 17; F5 15 | 0.511 ± 0.014 | 0.720 ± 0.009 |
| small ResNet, attention pool | 204 bands | F1 17; F2 16; F3 4; F4 8; F5 13 | 0.508 ± 0.025 | 0.713 ± 0.023 |
| CNN + ECA, mean pool | 204 bands | F1 16; F2 6; F3 6; F4 8; F5 17 | 0.513 ± 0.020 | 0.716 ± 0.018 |
| CNN + ECA, attention pool | 204 bands | F1 9; F2 3; F3 10; F4 17; F5 1 | 0.499 ± 0.014 | 0.718 ± 0.013 |
| CNN + CBAM, mean pool | 204 bands | F1 1; F2 12; F3 8; F4 13; F5 7 | 0.505 ± 0.020 | 0.725 ± 0.013 |
| CNN + CBAM, attention pool | 204 bands | F1 17; F2 9; F3 8; F4 8; F5 5 | 0.504 ± 0.026 | 0.713 ± 0.020 |
| small ResNet + ECA, mean pool | 204 bands | F1 16; F2 14; F3 6; F4 9; F5 14 | 0.539 ± 0.033 | 0.741 ± 0.016 |
| small ResNet + ECA, attention pool | 204 bands | F1 15; F2 12; F3 4; F4 1; F5 15 | 0.502 ± 0.019 | 0.707 ± 0.007 |
| small ResNet + CBAM, mean pool | 204 bands | F1 13; F2 16; F3 15; F4 11; F5 1 | 0.523 ± 0.040 | 0.729 ± 0.012 |
| small ResNet + CBAM, attention pool | 204 bands | F1 16; F2 18; F3 17; F4 18; F5 17 | 0.516 ± 0.041 | 0.715 ± 0.027 |
| CNN, mean pool | RGB | F1 16; F2 14; F3 10; F4 1; F5 16 | 0.512 ± 0.010 | 0.739 ± 0.008 |
| CNN, attention pool | RGB | F1 14; F2 17; F3 6; F4 3; F5 13 | 0.498 ± 0.014 | 0.729 ± 0.006 |
| small ResNet, mean pool | RGB | F1 1; F2 13; F3 5; F4 16; F5 17 | 0.512 ± 0.013 | 0.730 ± 0.011 |
| small ResNet, attention pool | RGB | F1 1; F2 18; F3 1; F4 12; F5 15 | 0.504 ± 0.024 | 0.735 ± 0.009 |
| CNN + ECA, mean pool | RGB | F1 14; F2 9; F3 3; F4 11; F5 18 | 0.517 ± 0.013 | 0.748 ± 0.006 |
| CNN + ECA, attention pool | RGB | F1 10; F2 18; F3 12; F4 15; F5 14 | 0.514 ± 0.013 | 0.740 ± 0.005 |
| CNN + CBAM, mean pool | RGB | F1 18; F2 13; F3 17; F4 14; F5 16 | 0.524 ± 0.037 | 0.734 ± 0.010 |
| CNN + CBAM, attention pool | RGB | F1 1; F2 14; F3 3; F4 14; F5 18 | 0.523 ± 0.028 | 0.745 ± 0.012 |
| small ResNet + ECA, mean pool | RGB | F1 9; F2 17; F3 5; F4 18; F5 13 | 0.514 ± 0.013 | 0.744 ± 0.004 |
| small ResNet + ECA, attention pool | RGB | F1 16; F2 13; F3 6; F4 11; F5 18 | 0.507 ± 0.016 | 0.731 ± 0.005 |
| small ResNet + CBAM, mean pool | RGB | F1 18; F2 16; F3 13; F4 15; F5 15 | 0.516 ± 0.009 | 0.741 ± 0.007 |
| small ResNet + CBAM, attention pool | RGB | F1 16; F2 18; F3 3; F4 17; F5 17 | 0.501 ± 0.012 | 0.738 ± 0.013 |

## Red blotch, pooled, all 998 leaves

| method (tuned per fold) | bands | setting chosen per fold (F = fold) | bal. acc. (mean ± SD) | AUPRC (mean ± SD) |
|---|---|---|---|---|
| *chance* |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  | 0.663 | 0.808 |
| *logistic regression* | RGB |  | 0.641 | 0.792 |
| *variety-only rule* |  |  | 0.706 | 0.853 |
| CNN, mean pool | 204 bands | F1 14; F2 4; F3 18; F4 18; F5 3 | 0.670 ± 0.010 | 0.823 ± 0.005 |
| CNN, attention pool | 204 bands | F1 13; F2 6; F3 2; F4 3; F5 3 | 0.672 ± 0.013 | 0.832 ± 0.009 |
| small ResNet, mean pool | 204 bands | F1 18; F2 4; F3 8; F4 6; F5 9 | 0.675 ± 0.014 | 0.829 ± 0.010 |
| small ResNet, attention pool | 204 bands | F1 15; F2 4; F3 13; F4 12; F5 3 | 0.674 ± 0.011 | 0.825 ± 0.004 |
| CNN + ECA, mean pool | 204 bands | F1 17; F2 17; F3 6; F4 14; F5 6 | 0.678 ± 0.016 | 0.826 ± 0.012 |
| CNN + ECA, attention pool | 204 bands | F1 16; F2 17; F3 12; F4 14; F5 3 | 0.677 ± 0.019 | 0.825 ± 0.011 |
| CNN + CBAM, mean pool | 204 bands | F1 15; F2 14; F3 12; F4 2; F5 4 | 0.678 ± 0.007 | 0.834 ± 0.012 |
| CNN + CBAM, attention pool | 204 bands | F1 11; F2 18; F3 12; F4 6; F5 10 | 0.683 ± 0.007 | 0.839 ± 0.003 |
| small ResNet + ECA, mean pool | 204 bands | F1 18; F2 1; F3 14; F4 13; F5 2 | 0.676 ± 0.012 | 0.832 ± 0.007 |
| small ResNet + ECA, attention pool | 204 bands | F1 17; F2 9; F3 17; F4 11; F5 3 | 0.673 ± 0.010 | 0.833 ± 0.004 |
| small ResNet + CBAM, mean pool | 204 bands | F1 14; F2 9; F3 2; F4 2; F5 5 | 0.682 ± 0.016 | 0.839 ± 0.008 |
| small ResNet + CBAM, attention pool | 204 bands | F1 14; F2 15; F3 17; F4 7; F5 3 | 0.674 ± 0.011 | 0.827 ± 0.009 |
| CNN, mean pool | RGB | F1 15; F2 2; F3 17; F4 16; F5 4 | 0.664 ± 0.006 | 0.831 ± 0.006 |
| CNN, attention pool | RGB | F1 12; F2 8; F3 17; F4 18; F5 10 | 0.671 ± 0.005 | 0.831 ± 0.004 |
| small ResNet, mean pool | RGB | F1 14; F2 10; F3 9; F4 16; F5 2 | 0.663 ± 0.008 | 0.822 ± 0.010 |
| small ResNet, attention pool | RGB | F1 1; F2 10; F3 13; F4 17; F5 2 | 0.673 ± 0.003 | 0.829 ± 0.004 |
| CNN + ECA, mean pool | RGB | F1 12; F2 7; F3 8; F4 16; F5 6 | 0.671 ± 0.009 | 0.834 ± 0.007 |
| CNN + ECA, attention pool | RGB | F1 10; F2 5; F3 8; F4 17; F5 6 | 0.663 ± 0.009 | 0.835 ± 0.008 |
| CNN + CBAM, mean pool | RGB | F1 13; F2 16; F3 6; F4 18; F5 2 | 0.672 ± 0.018 | 0.830 ± 0.006 |
| CNN + CBAM, attention pool | RGB | F1 10; F2 3; F3 7; F4 18; F5 2 | 0.684 ± 0.005 | 0.842 ± 0.007 |
| small ResNet + ECA, mean pool | RGB | F1 13; F2 7; F3 18; F4 18; F5 5 | 0.671 ± 0.020 | 0.832 ± 0.011 |
| small ResNet + ECA, attention pool | RGB | F1 2; F2 17; F3 18; F4 18; F5 6 | 0.673 ± 0.012 | 0.833 ± 0.011 |
| small ResNet + CBAM, mean pool | RGB | F1 7; F2 5; F3 14; F4 16; F5 2 | 0.674 ± 0.014 | 0.835 ± 0.008 |
| small ResNet + CBAM, attention pool | RGB | F1 4; F2 7; F3 17; F4 9; F5 5 | 0.675 ± 0.014 | 0.839 ± 0.005 |
| six-head CNN, AdamW, LS | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.687 ± 0.017 | 0.850 ± 0.004 |
| six-head CNN, AdamW, MGDA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.675 ± 0.015 | 0.830 ± 0.011 |
| six-head CNN, AdamW, MGDA-GN | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.677 ± 0.012 | 0.837 ± 0.009 |
| six-head CNN, AdamW, MGDA-LN | 204 bands | F1 6; F2 6; F3 11; F4 6; F5 6 | 0.680 ± 0.016 | 0.834 ± 0.002 |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | F1 6; F2 11; F3 11; F4 6; F5 6 | 0.681 ± 0.014 | 0.840 ± 0.009 |
| six-head CNN, AdamW, SVD-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.672 ± 0.013 | 0.834 ± 0.007 |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | F1 6; F2 6; F3 6; F4 6; F5 6 | 0.671 ± 0.023 | 0.836 ± 0.007 |
| six-head CNN, AdamW, UPGrad | 204 bands | F1 6; F2 11; F3 11; F4 11; F5 6 | 0.687 ± 0.012 | 0.848 ± 0.007 |
| six-head small ResNet, AdamW, LS | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands |  | pending (0 of 3 settings) |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands |  | pending (0 of 3 settings) |  |
| six-head CNN, SGD, LS | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-GN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LN | 204 bands |  | pending (3 of 5 settings) |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head CNN, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, LS | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands |  | pending (1 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands |  | pending (2 of 5 settings) |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | 204 bands |  | pending (2 of 5 settings) |  |
| six-head CNN, AdamW, LS | RGB | F1 11; F2 11; F3 6; F4 6; F5 6 | 0.688 ± 0.010 | 0.854 ± 0.005 |
| six-head CNN, AdamW, MGDA | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-GN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, MGDA-LGN | RGB |  | pending (2 of 3 settings) |  |
| six-head CNN, AdamW, SVD-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB |  | pending (0 of 3 settings) |  |
| six-head CNN, AdamW, UPGrad | RGB |  | pending (2 of 3 settings) |  |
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
| six-head small ResNet, SGD, LS | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-GN | RGB |  | pending (4 of 5 settings) |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | F1 S23; F2 S11; F3 S11; F4 S5; F5 S5 | 0.675 ± 0.014 | 0.843 ± 0.005 |
| six-head small ResNet, SGD, MGDA-LGN | RGB | F1 S17; F2 S11; F3 S11; F4 S11; F5 S5 | 0.691 ± 0.012 | 0.850 ± 0.004 |
| six-head small ResNet, SGD, SVD-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB |  | pending (0 of 5 settings) |  |
| six-head small ResNet, SGD, UPGrad | RGB | F1 S17; F2 S11; F3 S17; F4 S11; F5 S11 | 0.688 ± 0.008 | 0.847 ± 0.009 |
