# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, SGD, LS | 0.870 ± 0.020 |
| six-head CNN, SGD, MGDA | 0.862 ± 0.023 |
| six-head CNN, SGD, MGDA-GN | 0.876 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.913 ± 0.057 | 0.956 ± 0.031 |
| six-head CNN, SGD, LS | Cab Franc | 0.812 ± 0.038 | 0.832 ± 0.026 |
| six-head CNN, SGD, LS | Chardonnay | 0.959 ± 0.011 | 0.958 ± 0.028 |
| six-head CNN, SGD, LS | Vidal | 0.795 ± 0.017 | 0.749 ± 0.051 |
| six-head CNN, SGD, MGDA | Baco | 0.956 ± 0.022 | 0.935 ± 0.030 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.731 ± 0.056 | 0.845 ± 0.052 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.962 ± 0.018 | 0.937 ± 0.029 |
| six-head CNN, SGD, MGDA | Vidal | 0.800 ± 0.050 | 0.738 ± 0.047 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.963 ± 0.039 | 0.951 ± 0.035 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.820 ± 0.055 | 0.830 ± 0.039 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.931 ± 0.063 | 0.942 ± 0.032 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.789 ± 0.038 | 0.787 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 226.4 | 0.0 | 6.8 | 14.8 |
| six-head CNN, SGD, LS | Cab Franc | 1.8 | 203.0 | 2.2 | 43.0 |
| six-head CNN, SGD, LS | Chardonnay | 0.0 | 0.4 | 239.8 | 9.8 |
| six-head CNN, SGD, LS | Vidal | 8.8 | 40.8 | 1.6 | 198.8 |
| six-head CNN, SGD, MGDA | Baco | 237.0 | 0.0 | 4.2 | 6.8 |
| six-head CNN, SGD, MGDA | Cab Franc | 1.6 | 182.8 | 8.0 | 57.6 |
| six-head CNN, SGD, MGDA | Chardonnay | 1.4 | 1.6 | 240.4 | 6.6 |
| six-head CNN, SGD, MGDA | Vidal | 13.6 | 32.0 | 4.4 | 200.0 |
| six-head CNN, SGD, MGDA-GN | Baco | 238.8 | 0.0 | 6.6 | 2.6 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.0 | 205.0 | 5.2 | 39.8 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.6 | 4.4 | 232.8 | 12.2 |
| six-head CNN, SGD, MGDA-GN | Vidal | 11.8 | 37.8 | 3.2 | 197.2 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.695 ± 0.003 | 0.852 ± 0.023 | 0.641 ± 0.009 | 0.450 ± 0.004 | 0.589 ± 0.007 |
| six-head CNN, SGD, MGDA | 0.693 ± 0.013 | 0.589 ± 0.039 | 0.729 ± 0.023 | 0.429 ± 0.016 | 0.496 ± 0.019 |
| six-head CNN, SGD, MGDA-GN | 0.696 ± 0.007 | 0.763 ± 0.022 | 0.673 ± 0.010 | 0.446 ± 0.008 | 0.563 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 218.0 | 38.0 | 266.2 | 475.8 |
| six-head CNN, SGD, MGDA | 150.8 | 105.2 | 201.2 | 540.8 |
| six-head CNN, SGD, MGDA-GN | 195.4 | 60.6 | 242.4 | 499.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 ± 0.015 | 0.619 ± 0.032 | 0.763 ± 0.022 | 0.822 ± 0.009 | 0.706 ± 0.020 |
| six-head CNN, SGD, MGDA | 0.677 ± 0.007 | 0.674 ± 0.020 | 0.681 ± 0.046 | 0.789 ± 0.020 | 0.727 ± 0.005 |
| six-head CNN, SGD, MGDA-GN | 0.686 ± 0.021 | 0.653 ± 0.056 | 0.743 ± 0.045 | 0.819 ± 0.014 | 0.725 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 394.6 | 242.4 | 85.6 | 275.4 |
| six-head CNN, SGD, MGDA | 429.4 | 207.6 | 115.2 | 245.8 |
| six-head CNN, SGD, MGDA-GN | 416.0 | 221.0 | 92.8 | 268.2 |
