# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, SGD, LS | 0.898 ± 0.010 |
| six-head CNN, SGD, MGDA | 0.882 ± 0.014 |
| six-head CNN, SGD, MGDA-GN | 0.881 ± 0.009 |
| six-head CNN, SGD, MGDA-LN | 0.869 ± 0.021 |
| six-head CNN, SGD, MGDA-LGN | 0.876 ± 0.009 |
| six-head CNN, SGD, UPGrad | 0.894 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.958 ± 0.017 | 0.976 ± 0.018 |
| six-head CNN, SGD, LS | Cab Franc | 0.841 ± 0.016 | 0.851 ± 0.040 |
| six-head CNN, SGD, LS | Chardonnay | 0.978 ± 0.013 | 0.958 ± 0.018 |
| six-head CNN, SGD, LS | Vidal | 0.818 ± 0.028 | 0.813 ± 0.013 |
| six-head CNN, SGD, MGDA | Baco | 0.992 ± 0.010 | 0.978 ± 0.020 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.793 ± 0.058 | 0.800 ± 0.030 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.974 ± 0.009 | 0.948 ± 0.023 |
| six-head CNN, SGD, MGDA | Vidal | 0.771 ± 0.025 | 0.801 ± 0.054 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.964 ± 0.023 | 0.977 ± 0.020 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.794 ± 0.036 | 0.818 ± 0.022 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.978 ± 0.009 | 0.911 ± 0.046 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.791 ± 0.029 | 0.821 ± 0.052 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.965 ± 0.023 | 0.967 ± 0.024 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.805 ± 0.073 | 0.778 ± 0.023 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.939 ± 0.047 | 0.937 ± 0.024 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.768 ± 0.018 | 0.802 ± 0.056 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.968 ± 0.042 | 0.972 ± 0.017 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.799 ± 0.034 | 0.803 ± 0.022 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.968 ± 0.014 | 0.918 ± 0.041 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.769 ± 0.022 | 0.809 ± 0.043 |
| six-head CNN, SGD, UPGrad | Baco | 0.964 ± 0.010 | 0.947 ± 0.047 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.848 ± 0.064 | 0.843 ± 0.062 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.955 ± 0.054 | 0.958 ± 0.010 |
| six-head CNN, SGD, UPGrad | Vidal | 0.811 ± 0.023 | 0.841 ± 0.060 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237.6 | 0.0 | 6.2 | 4.2 |
| six-head CNN, SGD, LS | Cab Franc | 0.0 | 210.2 | 2.0 | 37.8 |
| six-head CNN, SGD, LS | Chardonnay | 0.2 | 0.2 | 244.4 | 5.2 |
| six-head CNN, SGD, LS | Vidal | 5.8 | 37.2 | 2.6 | 204.4 |
| six-head CNN, SGD, MGDA | Baco | 246.0 | 0.0 | 1.4 | 0.6 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.0 | 198.2 | 9.8 | 42.0 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.0 | 0.4 | 243.4 | 6.2 |
| six-head CNN, SGD, MGDA | Vidal | 5.6 | 49.2 | 2.4 | 192.8 |
| six-head CNN, SGD, MGDA-GN | Baco | 239.0 | 0.0 | 8.2 | 0.8 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.0 | 198.4 | 13.6 | 38.0 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.2 | 0.0 | 244.4 | 5.4 |
| six-head CNN, SGD, MGDA-GN | Vidal | 5.4 | 44.2 | 2.6 | 197.8 |
| six-head CNN, SGD, MGDA-LN | Baco | 239.4 | 0.0 | 6.2 | 2.4 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.0 | 201.2 | 8.2 | 40.6 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.2 | 9.6 | 234.8 | 5.4 |
| six-head CNN, SGD, MGDA-LN | Vidal | 8.0 | 48.4 | 1.6 | 192.0 |
| six-head CNN, SGD, MGDA-LGN | Baco | 240.0 | 0.2 | 6.8 | 1.0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.0 | 199.8 | 12.6 | 37.6 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.4 | 0.4 | 242.0 | 7.2 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6.6 | 48.6 | 2.6 | 192.2 |
| six-head CNN, SGD, UPGrad | Baco | 239.0 | 0.4 | 4.8 | 3.8 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.6 | 212.0 | 5.6 | 31.8 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.2 | 7.2 | 238.8 | 3.8 |
| six-head CNN, SGD, UPGrad | Vidal | 13.0 | 34.0 | 0.2 | 202.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.701 ± 0.005 | 0.864 ± 0.030 | 0.645 ± 0.009 | 0.456 ± 0.006 | 0.597 ± 0.011 |
| six-head CNN, SGD, MGDA | 0.693 ± 0.010 | 0.754 ± 0.054 | 0.673 ± 0.023 | 0.443 ± 0.011 | 0.557 ± 0.019 |
| six-head CNN, SGD, MGDA-GN | 0.692 ± 0.005 | 0.852 ± 0.030 | 0.637 ± 0.010 | 0.448 ± 0.005 | 0.587 ± 0.011 |
| six-head CNN, SGD, MGDA-LN | 0.696 ± 0.005 | 0.802 ± 0.039 | 0.660 ± 0.012 | 0.448 ± 0.006 | 0.575 ± 0.014 |
| six-head CNN, SGD, MGDA-LGN | 0.696 ± 0.008 | 0.858 ± 0.009 | 0.640 ± 0.012 | 0.451 ± 0.008 | 0.591 ± 0.007 |
| six-head CNN, SGD, UPGrad | 0.689 ± 0.010 | 0.864 ± 0.032 | 0.629 ± 0.019 | 0.445 ± 0.008 | 0.588 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 221.2 | 34.8 | 263.4 | 478.6 |
| six-head CNN, SGD, MGDA | 193.0 | 63.0 | 243.0 | 499.0 |
| six-head CNN, SGD, MGDA-GN | 218.0 | 38.0 | 269.0 | 473.0 |
| six-head CNN, SGD, MGDA-LN | 205.4 | 50.6 | 252.6 | 489.4 |
| six-head CNN, SGD, MGDA-LGN | 219.6 | 36.4 | 267.2 | 474.8 |
| six-head CNN, SGD, UPGrad | 221.2 | 34.8 | 275.6 | 466.4 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 ± 0.009 | 0.615 ± 0.023 | 0.768 ± 0.020 | 0.824 ± 0.008 | 0.704 ± 0.013 |
| six-head CNN, SGD, MGDA | 0.685 ± 0.008 | 0.649 ± 0.019 | 0.750 ± 0.025 | 0.821 ± 0.011 | 0.725 ± 0.010 |
| six-head CNN, SGD, MGDA-GN | 0.679 ± 0.010 | 0.632 ± 0.018 | 0.762 ± 0.012 | 0.824 ± 0.006 | 0.715 ± 0.012 |
| six-head CNN, SGD, MGDA-LN | 0.674 ± 0.010 | 0.633 ± 0.025 | 0.746 ± 0.031 | 0.815 ± 0.014 | 0.712 ± 0.013 |
| six-head CNN, SGD, MGDA-LGN | 0.678 ± 0.006 | 0.635 ± 0.014 | 0.756 ± 0.008 | 0.821 ± 0.002 | 0.716 ± 0.008 |
| six-head CNN, SGD, UPGrad | 0.671 ± 0.015 | 0.621 ± 0.036 | 0.758 ± 0.035 | 0.820 ± 0.015 | 0.706 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 391.8 | 245.2 | 83.6 | 277.4 |
| six-head CNN, SGD, MGDA | 413.4 | 223.6 | 90.4 | 270.6 |
| six-head CNN, SGD, MGDA-GN | 402.6 | 234.4 | 86.0 | 275.0 |
| six-head CNN, SGD, MGDA-LN | 403.4 | 233.6 | 91.8 | 269.2 |
| six-head CNN, SGD, MGDA-LGN | 404.2 | 232.8 | 88.2 | 272.8 |
| six-head CNN, SGD, UPGrad | 395.4 | 241.6 | 87.2 | 273.8 |
