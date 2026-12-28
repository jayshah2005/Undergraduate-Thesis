# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, SGD, LS | 0.889 ± 0.011 |
| six-head CNN, SGD, MGDA | 0.872 ± 0.016 |
| six-head CNN, SGD, MGDA-GN | 0.873 ± 0.017 |
| six-head CNN, SGD, MGDA-LN | 0.874 ± 0.024 |
| six-head CNN, SGD, MGDA-LGN | 0.871 ± 0.009 |
| six-head CNN, SGD, UPGrad | 0.890 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.959 ± 0.037 | 0.957 ± 0.023 |
| six-head CNN, SGD, LS | Cab Franc | 0.830 ± 0.029 | 0.839 ± 0.013 |
| six-head CNN, SGD, LS | Chardonnay | 0.970 ± 0.019 | 0.982 ± 0.013 |
| six-head CNN, SGD, LS | Vidal | 0.798 ± 0.012 | 0.783 ± 0.025 |
| six-head CNN, SGD, MGDA | Baco | 0.976 ± 0.024 | 0.960 ± 0.025 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.790 ± 0.051 | 0.804 ± 0.060 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.942 ± 0.045 | 0.944 ± 0.018 |
| six-head CNN, SGD, MGDA | Vidal | 0.779 ± 0.054 | 0.785 ± 0.030 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.985 ± 0.017 | 0.985 ± 0.013 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.769 ± 0.042 | 0.779 ± 0.045 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.980 ± 0.013 | 0.922 ± 0.034 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.758 ± 0.055 | 0.806 ± 0.055 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.942 ± 0.051 | 0.953 ± 0.034 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.823 ± 0.063 | 0.813 ± 0.021 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.946 ± 0.019 | 0.955 ± 0.045 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.784 ± 0.029 | 0.786 ± 0.062 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.939 ± 0.037 | 0.979 ± 0.022 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.828 ± 0.041 | 0.787 ± 0.017 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.942 ± 0.042 | 0.931 ± 0.026 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.776 ± 0.016 | 0.799 ± 0.049 |
| six-head CNN, SGD, UPGrad | Baco | 0.943 ± 0.022 | 0.959 ± 0.026 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.855 ± 0.043 | 0.836 ± 0.024 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.959 ± 0.025 | 0.963 ± 0.016 |
| six-head CNN, SGD, UPGrad | Vidal | 0.805 ± 0.044 | 0.812 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237.8 | 0.0 | 1.4 | 8.8 |
| six-head CNN, SGD, LS | Cab Franc | 0.2 | 207.6 | 2.0 | 40.2 |
| six-head CNN, SGD, LS | Chardonnay | 0.0 | 1.2 | 242.4 | 6.4 |
| six-head CNN, SGD, LS | Vidal | 10.6 | 38.8 | 1.2 | 199.4 |
| six-head CNN, SGD, MGDA | Baco | 242.0 | 0.0 | 4.6 | 1.4 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.0 | 197.4 | 6.6 | 46.0 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.2 | 7.6 | 235.6 | 6.6 |
| six-head CNN, SGD, MGDA | Vidal | 10.0 | 42.2 | 3.0 | 194.8 |
| six-head CNN, SGD, MGDA-GN | Baco | 244.4 | 0.0 | 3.0 | 0.6 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.0 | 192.2 | 16.2 | 41.6 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.0 | 0.4 | 245.0 | 4.6 |
| six-head CNN, SGD, MGDA-GN | Vidal | 3.8 | 54.8 | 1.8 | 189.6 |
| six-head CNN, SGD, MGDA-LN | Baco | 233.6 | 0.0 | 5.6 | 8.8 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.4 | 205.8 | 5.6 | 38.2 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.6 | 4.6 | 236.6 | 8.2 |
| six-head CNN, SGD, MGDA-LN | Vidal | 10.6 | 43.0 | 0.4 | 196.0 |
| six-head CNN, SGD, MGDA-LGN | Baco | 232.8 | 0.0 | 8.6 | 6.6 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.2 | 207.0 | 6.4 | 36.4 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.4 | 7.6 | 235.6 | 6.4 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 4.6 | 48.6 | 2.8 | 194.0 |
| six-head CNN, SGD, UPGrad | Baco | 233.8 | 0.4 | 4.8 | 9.0 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.2 | 213.8 | 4.2 | 31.8 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.0 | 3.4 | 239.8 | 6.8 |
| six-head CNN, SGD, UPGrad | Vidal | 9.8 | 38.6 | 0.4 | 201.2 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.695 ± 0.010 | 0.862 ± 0.026 | 0.637 ± 0.019 | 0.451 ± 0.008 | 0.592 ± 0.009 |
| six-head CNN, SGD, MGDA | 0.701 ± 0.010 | 0.732 ± 0.061 | 0.690 ± 0.019 | 0.449 ± 0.014 | 0.556 ± 0.027 |
| six-head CNN, SGD, MGDA-GN | 0.695 ± 0.008 | 0.855 ± 0.019 | 0.640 ± 0.015 | 0.450 ± 0.007 | 0.590 ± 0.006 |
| six-head CNN, SGD, MGDA-LN | 0.696 ± 0.008 | 0.730 ± 0.095 | 0.685 ± 0.025 | 0.443 ± 0.013 | 0.550 ± 0.037 |
| six-head CNN, SGD, MGDA-LGN | 0.702 ± 0.006 | 0.811 ± 0.030 | 0.664 ± 0.011 | 0.455 ± 0.007 | 0.583 ± 0.011 |
| six-head CNN, SGD, UPGrad | 0.696 ± 0.003 | 0.824 ± 0.050 | 0.652 ± 0.018 | 0.449 ± 0.004 | 0.581 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 220.6 | 35.4 | 269.0 | 473.0 |
| six-head CNN, SGD, MGDA | 187.4 | 68.6 | 230.0 | 512.0 |
| six-head CNN, SGD, MGDA-GN | 219.0 | 37.0 | 267.4 | 474.6 |
| six-head CNN, SGD, MGDA-LN | 186.8 | 69.2 | 233.8 | 508.2 |
| six-head CNN, SGD, MGDA-LGN | 207.6 | 48.4 | 249.0 | 493.0 |
| six-head CNN, SGD, UPGrad | 211.0 | 45.0 | 258.4 | 483.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.674 ± 0.011 | 0.625 ± 0.023 | 0.761 ± 0.018 | 0.822 ± 0.008 | 0.710 ± 0.014 |
| six-head CNN, SGD, MGDA | 0.684 ± 0.003 | 0.664 ± 0.029 | 0.719 ± 0.047 | 0.808 ± 0.019 | 0.728 ± 0.010 |
| six-head CNN, SGD, MGDA-GN | 0.682 ± 0.007 | 0.640 ± 0.017 | 0.756 ± 0.021 | 0.823 ± 0.010 | 0.720 ± 0.009 |
| six-head CNN, SGD, MGDA-LN | 0.680 ± 0.019 | 0.674 ± 0.057 | 0.690 ± 0.067 | 0.795 ± 0.022 | 0.728 ± 0.028 |
| six-head CNN, SGD, MGDA-LGN | 0.682 ± 0.005 | 0.652 ± 0.008 | 0.736 ± 0.022 | 0.813 ± 0.011 | 0.724 ± 0.003 |
| six-head CNN, SGD, UPGrad | 0.672 ± 0.017 | 0.632 ± 0.034 | 0.742 ± 0.026 | 0.813 ± 0.013 | 0.711 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 398.4 | 238.6 | 86.4 | 274.6 |
| six-head CNN, SGD, MGDA | 422.8 | 214.2 | 101.4 | 259.6 |
| six-head CNN, SGD, MGDA-GN | 407.6 | 229.4 | 88.0 | 273.0 |
| six-head CNN, SGD, MGDA-LN | 429.4 | 207.6 | 111.8 | 249.2 |
| six-head CNN, SGD, MGDA-LGN | 415.4 | 221.6 | 95.4 | 265.6 |
| six-head CNN, SGD, UPGrad | 402.8 | 234.2 | 93.0 | 268.0 |
