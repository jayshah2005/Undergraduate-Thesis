# Six-head CNN (MOO): CNN, AdamW, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, AdamW, LS | 0.872 ± 0.012 |
| six-head CNN, AdamW, MGDA | 0.811 ± 0.020 |
| six-head CNN, AdamW, MGDA-GN | 0.807 ± 0.027 |
| six-head CNN, AdamW, MGDA-LN | 0.828 ± 0.015 |
| six-head CNN, AdamW, MGDA-LGN | 0.848 ± 0.012 |
| six-head CNN, AdamW, UPGrad | 0.877 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.888 ± 0.042 | 0.898 ± 0.016 |
| six-head CNN, AdamW, LS | Cab Franc | 0.867 ± 0.025 | 0.879 ± 0.020 |
| six-head CNN, AdamW, LS | Chardonnay | 0.934 ± 0.020 | 0.880 ± 0.031 |
| six-head CNN, AdamW, LS | Vidal | 0.799 ± 0.028 | 0.832 ± 0.025 |
| six-head CNN, AdamW, MGDA | Baco | 0.864 ± 0.015 | 0.733 ± 0.045 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.778 ± 0.049 | 0.870 ± 0.057 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.794 ± 0.038 | 0.837 ± 0.045 |
| six-head CNN, AdamW, MGDA | Vidal | 0.808 ± 0.021 | 0.834 ± 0.015 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.848 ± 0.036 | 0.718 ± 0.088 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.790 ± 0.039 | 0.885 ± 0.047 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.799 ± 0.064 | 0.846 ± 0.056 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.791 ± 0.052 | 0.830 ± 0.032 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.859 ± 0.041 | 0.759 ± 0.062 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.808 ± 0.026 | 0.889 ± 0.045 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.831 ± 0.039 | 0.849 ± 0.028 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.815 ± 0.053 | 0.842 ± 0.021 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.852 ± 0.059 | 0.825 ± 0.042 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.844 ± 0.035 | 0.893 ± 0.035 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.857 ± 0.036 | 0.843 ± 0.038 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.840 ± 0.028 | 0.843 ± 0.033 |
| six-head CNN, AdamW, UPGrad | Baco | 0.902 ± 0.029 | 0.887 ± 0.032 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.867 ± 0.033 | 0.876 ± 0.045 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.925 ± 0.033 | 0.902 ± 0.041 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.813 ± 0.039 | 0.846 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 220.2 | 1.4 | 14.8 | 11.6 |
| six-head CNN, AdamW, LS | Cab Franc | 3.4 | 216.8 | 9.2 | 20.6 |
| six-head CNN, AdamW, LS | Chardonnay | 7.8 | 0.2 | 233.4 | 8.6 |
| six-head CNN, AdamW, LS | Vidal | 13.8 | 28.2 | 8.2 | 199.8 |
| six-head CNN, AdamW, MGDA | Baco | 214.2 | 10.4 | 14.8 | 8.6 |
| six-head CNN, AdamW, MGDA | Cab Franc | 13.8 | 194.6 | 19.0 | 22.6 |
| six-head CNN, AdamW, MGDA | Chardonnay | 36.8 | 5.6 | 198.4 | 9.2 |
| six-head CNN, AdamW, MGDA | Vidal | 28.4 | 14.2 | 5.4 | 202.0 |
| six-head CNN, AdamW, MGDA-GN | Baco | 210.4 | 7.8 | 14.2 | 15.6 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 20.2 | 197.6 | 15.6 | 16.6 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 38.6 | 2.6 | 199.8 | 9.0 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 28.4 | 16.0 | 7.8 | 197.8 |
| six-head CNN, AdamW, MGDA-LN | Baco | 213.0 | 10.4 | 13.6 | 11.0 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 13.2 | 202.0 | 16.4 | 18.4 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 30.4 | 2.6 | 207.8 | 9.2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 26.0 | 13.0 | 7.2 | 203.8 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 211.2 | 6.0 | 19.6 | 11.2 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 5.4 | 211.0 | 14.6 | 19.0 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 24.6 | 1.8 | 214.2 | 9.4 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 15.8 | 18.0 | 6.2 | 210.0 |
| six-head CNN, AdamW, UPGrad | Baco | 223.8 | 4.8 | 9.6 | 9.8 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 5.8 | 216.8 | 10.0 | 17.4 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 8.6 | 0.4 | 231.2 | 9.8 |
| six-head CNN, AdamW, UPGrad | Vidal | 14.2 | 26.4 | 6.2 | 203.2 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.667 ± 0.004 | 0.856 ± 0.013 | 0.601 ± 0.004 | 0.426 ± 0.004 | 0.569 ± 0.006 |
| six-head CNN, AdamW, MGDA | 0.677 ± 0.008 | 0.618 ± 0.090 | 0.697 ± 0.041 | 0.413 ± 0.007 | 0.493 ± 0.031 |
| six-head CNN, AdamW, MGDA-GN | 0.664 ± 0.011 | 0.716 ± 0.034 | 0.646 ± 0.017 | 0.411 ± 0.011 | 0.523 ± 0.016 |
| six-head CNN, AdamW, MGDA-LN | 0.663 ± 0.007 | 0.704 ± 0.021 | 0.649 ± 0.014 | 0.409 ± 0.006 | 0.517 ± 0.008 |
| six-head CNN, AdamW, MGDA-LGN | 0.679 ± 0.004 | 0.759 ± 0.039 | 0.651 ± 0.018 | 0.429 ± 0.002 | 0.548 ± 0.010 |
| six-head CNN, AdamW, UPGrad | 0.677 ± 0.004 | 0.837 ± 0.042 | 0.622 ± 0.010 | 0.433 ± 0.006 | 0.571 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 219.2 | 36.8 | 295.8 | 446.2 |
| six-head CNN, AdamW, MGDA | 158.2 | 97.8 | 224.8 | 517.2 |
| six-head CNN, AdamW, MGDA-GN | 183.4 | 72.6 | 262.4 | 479.6 |
| six-head CNN, AdamW, MGDA-LN | 180.2 | 75.8 | 260.6 | 481.4 |
| six-head CNN, AdamW, MGDA-LGN | 194.4 | 61.6 | 259.2 | 482.8 |
| six-head CNN, AdamW, UPGrad | 214.2 | 41.8 | 280.2 | 461.8 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.663 ± 0.007 | 0.590 ± 0.017 | 0.792 ± 0.016 | 0.833 ± 0.008 | 0.691 ± 0.011 |
| six-head CNN, AdamW, MGDA | 0.668 ± 0.023 | 0.640 ± 0.040 | 0.717 ± 0.016 | 0.800 ± 0.010 | 0.710 ± 0.027 |
| six-head CNN, AdamW, MGDA-GN | 0.666 ± 0.016 | 0.635 ± 0.035 | 0.720 ± 0.032 | 0.801 ± 0.012 | 0.708 ± 0.020 |
| six-head CNN, AdamW, MGDA-LN | 0.668 ± 0.022 | 0.628 ± 0.049 | 0.740 ± 0.031 | 0.810 ± 0.009 | 0.706 ± 0.029 |
| six-head CNN, AdamW, MGDA-LGN | 0.671 ± 0.011 | 0.625 ± 0.030 | 0.753 ± 0.026 | 0.817 ± 0.010 | 0.708 ± 0.016 |
| six-head CNN, AdamW, UPGrad | 0.670 ± 0.008 | 0.613 ± 0.024 | 0.770 ± 0.024 | 0.825 ± 0.010 | 0.703 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 375.8 | 261.2 | 75.2 | 285.8 |
| six-head CNN, AdamW, MGDA | 407.4 | 229.6 | 102.0 | 259.0 |
| six-head CNN, AdamW, MGDA-GN | 404.4 | 232.6 | 101.0 | 260.0 |
| six-head CNN, AdamW, MGDA-LN | 400.0 | 237.0 | 94.0 | 267.0 |
| six-head CNN, AdamW, MGDA-LGN | 398.2 | 238.8 | 89.2 | 271.8 |
| six-head CNN, AdamW, UPGrad | 390.6 | 246.4 | 83.0 | 278.0 |
