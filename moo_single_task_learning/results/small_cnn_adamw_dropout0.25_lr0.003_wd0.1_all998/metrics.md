# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, AdamW, LS | 0.852 ± 0.023 |
| six-head CNN, AdamW, MGDA | 0.827 ± 0.013 |
| six-head CNN, AdamW, MGDA-GN | 0.737 ± 0.076 |
| six-head CNN, AdamW, MGDA-LN | 0.771 ± 0.045 |
| six-head CNN, AdamW, MGDA-LGN | 0.823 ± 0.025 |
| six-head CNN, AdamW, SVD-PGA | 0.729 ± 0.041 |
| six-head CNN, AdamW, OSNMF-PGA | 0.759 ± 0.066 |
| six-head CNN, AdamW, UPGrad | 0.870 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.900 ± 0.071 | 0.918 ± 0.030 |
| six-head CNN, AdamW, LS | Cab Franc | 0.769 ± 0.096 | 0.813 ± 0.068 |
| six-head CNN, AdamW, LS | Chardonnay | 0.976 ± 0.020 | 0.936 ± 0.035 |
| six-head CNN, AdamW, LS | Vidal | 0.765 ± 0.039 | 0.755 ± 0.063 |
| six-head CNN, AdamW, MGDA | Baco | 0.869 ± 0.053 | 0.920 ± 0.063 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.764 ± 0.052 | 0.804 ± 0.074 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.953 ± 0.019 | 0.907 ± 0.059 |
| six-head CNN, AdamW, MGDA | Vidal | 0.722 ± 0.062 | 0.700 ± 0.056 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.776 ± 0.121 | 0.852 ± 0.134 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.590 ± 0.077 | 0.857 ± 0.139 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.924 ± 0.091 | 0.696 ± 0.116 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.658 ± 0.097 | 0.679 ± 0.188 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.814 ± 0.106 | 0.764 ± 0.156 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.697 ± 0.117 | 0.819 ± 0.100 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.927 ± 0.100 | 0.825 ± 0.108 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.646 ± 0.090 | 0.768 ± 0.093 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.881 ± 0.064 | 0.853 ± 0.120 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.752 ± 0.045 | 0.828 ± 0.120 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.905 ± 0.069 | 0.941 ± 0.048 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.753 ± 0.038 | 0.713 ± 0.052 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.755 ± 0.112 | 0.867 ± 0.068 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.688 ± 0.099 | 0.777 ± 0.115 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.839 ± 0.101 | 0.763 ± 0.117 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.636 ± 0.199 | 0.586 ± 0.090 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.773 ± 0.107 | 0.802 ± 0.109 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.775 ± 0.116 | 0.730 ± 0.031 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.942 ± 0.047 | 0.799 ± 0.161 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.546 ± 0.114 | 0.753 ± 0.129 |
| six-head CNN, AdamW, UPGrad | Baco | 0.910 ± 0.061 | 0.944 ± 0.051 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.853 ± 0.074 | 0.791 ± 0.047 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.954 ± 0.031 | 0.964 ± 0.017 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.763 ± 0.027 | 0.799 ± 0.042 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 223.2 | 5.6 | 9.2 | 10.0 |
| six-head CNN, AdamW, LS | Cab Franc | 2.2 | 192.2 | 6.0 | 49.6 |
| six-head CNN, AdamW, LS | Chardonnay | 0.6 | 1.0 | 244.0 | 4.4 |
| six-head CNN, AdamW, LS | Vidal | 17.2 | 39.6 | 2.0 | 191.2 |
| six-head CNN, AdamW, MGDA | Baco | 215.6 | 0.8 | 7.0 | 24.6 |
| six-head CNN, AdamW, MGDA | Cab Franc | 6.2 | 191.0 | 5.8 | 47.0 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.8 | 3.6 | 238.2 | 7.4 |
| six-head CNN, AdamW, MGDA | Vidal | 12.4 | 44.4 | 12.6 | 180.6 |
| six-head CNN, AdamW, MGDA-GN | Baco | 192.4 | 2.0 | 39.8 | 13.8 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 10.6 | 147.4 | 33.2 | 58.8 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 1.6 | 2.6 | 231.0 | 14.8 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 24.6 | 23.0 | 38.0 | 164.4 |
| six-head CNN, AdamW, MGDA-LN | Baco | 201.8 | 8.0 | 23.6 | 14.6 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 22.2 | 174.2 | 19.4 | 34.2 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 12.6 | 3.0 | 231.8 | 2.6 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 43.4 | 33.0 | 12.2 | 161.4 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 218.6 | 0.4 | 2.6 | 26.4 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 8.6 | 188.0 | 9.4 | 44.0 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 2.6 | 14.6 | 226.2 | 6.6 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 30.4 | 28.2 | 3.2 | 188.2 |
| six-head CNN, AdamW, SVD-PGA | Baco | 187.2 | 1.0 | 20.6 | 39.2 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 6.2 | 172.0 | 16.8 | 55.0 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.4 | 20.2 | 209.8 | 19.6 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 24.4 | 32.2 | 34.4 | 159.0 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 191.6 | 10.0 | 30.0 | 16.4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 15.0 | 193.8 | 14.8 | 26.4 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 2.8 | 8.2 | 235.4 | 3.6 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 35.2 | 54.6 | 23.6 | 136.6 |
| six-head CNN, AdamW, UPGrad | Baco | 225.6 | 2.2 | 6.6 | 13.6 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 5.0 | 213.2 | 1.2 | 30.6 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 1.4 | 5.6 | 238.6 | 4.4 |
| six-head CNN, AdamW, UPGrad | Vidal | 8.0 | 50.0 | 1.2 | 190.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.691 ± 0.006 | 0.849 ± 0.045 | 0.637 ± 0.018 | 0.446 ± 0.006 | 0.585 ± 0.014 |
| six-head CNN, AdamW, MGDA | 0.700 ± 0.020 | 0.624 ± 0.051 | 0.726 ± 0.026 | 0.441 ± 0.027 | 0.516 ± 0.032 |
| six-head CNN, AdamW, MGDA-GN | 0.610 ± 0.044 | 0.783 ± 0.129 | 0.551 ± 0.094 | 0.377 ± 0.024 | 0.506 ± 0.033 |
| six-head CNN, AdamW, MGDA-LN | 0.655 ± 0.027 | 0.817 ± 0.092 | 0.598 ± 0.067 | 0.414 ± 0.015 | 0.547 ± 0.013 |
| six-head CNN, AdamW, MGDA-LGN | 0.679 ± 0.028 | 0.769 ± 0.089 | 0.647 ± 0.058 | 0.431 ± 0.023 | 0.550 ± 0.027 |
| six-head CNN, AdamW, SVD-PGA | 0.647 ± 0.047 | 0.680 ± 0.163 | 0.636 ± 0.101 | 0.395 ± 0.041 | 0.494 ± 0.054 |
| six-head CNN, AdamW, OSNMF-PGA | 0.648 ± 0.037 | 0.739 ± 0.062 | 0.616 ± 0.066 | 0.402 ± 0.030 | 0.519 ± 0.021 |
| six-head CNN, AdamW, UPGrad | 0.700 ± 0.009 | 0.840 ± 0.041 | 0.652 ± 0.024 | 0.455 ± 0.007 | 0.590 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 217.4 | 38.6 | 269.6 | 472.4 |
| six-head CNN, AdamW, MGDA | 159.8 | 96.2 | 203.2 | 538.8 |
| six-head CNN, AdamW, MGDA-GN | 200.4 | 55.6 | 333.2 | 408.8 |
| six-head CNN, AdamW, MGDA-LN | 209.2 | 46.8 | 298.0 | 444.0 |
| six-head CNN, AdamW, MGDA-LGN | 196.8 | 59.2 | 261.6 | 480.4 |
| six-head CNN, AdamW, SVD-PGA | 174.2 | 81.8 | 270.2 | 471.8 |
| six-head CNN, AdamW, OSNMF-PGA | 189.2 | 66.8 | 284.6 | 457.4 |
| six-head CNN, AdamW, UPGrad | 215.0 | 41.0 | 258.0 | 484.0 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.682 ± 0.016 | 0.640 ± 0.033 | 0.756 ± 0.036 | 0.823 ± 0.019 | 0.719 ± 0.019 |
| six-head CNN, AdamW, MGDA | 0.672 ± 0.038 | 0.685 ± 0.092 | 0.648 ± 0.074 | 0.776 ± 0.018 | 0.725 ± 0.052 |
| six-head CNN, AdamW, MGDA-GN | 0.610 ± 0.015 | 0.553 ± 0.070 | 0.712 ± 0.085 | 0.776 ± 0.029 | 0.642 ± 0.037 |
| six-head CNN, AdamW, MGDA-LN | 0.615 ± 0.020 | 0.537 ± 0.053 | 0.755 ± 0.043 | 0.795 ± 0.014 | 0.639 ± 0.035 |
| six-head CNN, AdamW, MGDA-LGN | 0.667 ± 0.024 | 0.681 ± 0.066 | 0.642 ± 0.061 | 0.771 ± 0.016 | 0.722 ± 0.034 |
| six-head CNN, AdamW, SVD-PGA | 0.631 ± 0.020 | 0.590 ± 0.088 | 0.702 ± 0.118 | 0.785 ± 0.050 | 0.668 ± 0.045 |
| six-head CNN, AdamW, OSNMF-PGA | 0.626 ± 0.036 | 0.568 ± 0.082 | 0.727 ± 0.068 | 0.788 ± 0.027 | 0.657 ± 0.055 |
| six-head CNN, AdamW, UPGrad | 0.678 ± 0.018 | 0.648 ± 0.041 | 0.731 ± 0.030 | 0.810 ± 0.010 | 0.719 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 407.4 | 229.6 | 88.0 | 273.0 |
| six-head CNN, AdamW, MGDA | 436.6 | 200.4 | 127.0 | 234.0 |
| six-head CNN, AdamW, MGDA-GN | 352.2 | 284.8 | 104.0 | 257.0 |
| six-head CNN, AdamW, MGDA-LN | 341.8 | 295.2 | 88.6 | 272.4 |
| six-head CNN, AdamW, MGDA-LGN | 434.0 | 203.0 | 129.4 | 231.6 |
| six-head CNN, AdamW, SVD-PGA | 376.0 | 261.0 | 107.6 | 253.4 |
| six-head CNN, AdamW, OSNMF-PGA | 362.0 | 275.0 | 98.6 | 262.4 |
| six-head CNN, AdamW, UPGrad | 412.8 | 224.2 | 97.0 | 264.0 |
