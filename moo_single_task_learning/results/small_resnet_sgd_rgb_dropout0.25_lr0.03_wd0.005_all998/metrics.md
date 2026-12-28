# Six-head CNN (MOO): small ResNet, SGD, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, LS | 0.797 ± 0.022 |
| six-head small ResNet, SGD, MGDA | 0.768 ± 0.007 |
| six-head small ResNet, SGD, MGDA-GN | 0.791 ± 0.034 |
| six-head small ResNet, SGD, MGDA-LN | 0.806 ± 0.033 |
| six-head small ResNet, SGD, MGDA-LGN | 0.794 ± 0.017 |
| six-head small ResNet, SGD, UPGrad | 0.833 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.818 ± 0.090 | 0.679 ± 0.037 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.821 ± 0.026 | 0.908 ± 0.041 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.750 ± 0.034 | 0.845 ± 0.039 |
| six-head small ResNet, SGD, LS | Vidal | 0.802 ± 0.036 | 0.801 ± 0.036 |
| six-head small ResNet, SGD, MGDA | Baco | 0.776 ± 0.075 | 0.637 ± 0.025 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.758 ± 0.017 | 0.932 ± 0.036 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.743 ± 0.042 | 0.812 ± 0.025 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.796 ± 0.033 | 0.763 ± 0.053 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.787 ± 0.087 | 0.748 ± 0.099 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.765 ± 0.042 | 0.891 ± 0.090 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.810 ± 0.053 | 0.786 ± 0.091 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.801 ± 0.044 | 0.782 ± 0.051 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.831 ± 0.064 | 0.737 ± 0.089 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.745 ± 0.037 | 0.933 ± 0.048 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.813 ± 0.032 | 0.827 ± 0.038 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.834 ± 0.062 | 0.771 ± 0.042 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.768 ± 0.052 | 0.726 ± 0.049 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.810 ± 0.033 | 0.908 ± 0.016 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.822 ± 0.047 | 0.813 ± 0.049 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.776 ± 0.034 | 0.753 ± 0.020 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.847 ± 0.078 | 0.799 ± 0.053 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.829 ± 0.059 | 0.873 ± 0.030 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.890 ± 0.024 | 0.870 ± 0.022 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.766 ± 0.069 | 0.795 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 202.8 | 6.6 | 15.6 | 23.0 |
| six-head small ResNet, SGD, LS | Cab Franc | 14.8 | 205.2 | 14.8 | 15.2 |
| six-head small ResNet, SGD, LS | Chardonnay | 50.0 | 0.6 | 187.4 | 12.0 |
| six-head small ResNet, SGD, LS | Vidal | 31.4 | 14.0 | 4.2 | 200.4 |
| six-head small ResNet, SGD, MGDA | Baco | 192.4 | 0.4 | 21.8 | 33.4 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 24.0 | 189.6 | 17.2 | 19.2 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 53.0 | 0.6 | 185.8 | 10.6 |
| six-head small ResNet, SGD, MGDA | Vidal | 33.6 | 13.0 | 4.4 | 199.0 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 195.2 | 6.8 | 26.6 | 19.4 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 12.6 | 191.2 | 24.0 | 22.2 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 31.4 | 1.0 | 202.6 | 15.0 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 24.6 | 17.8 | 7.4 | 200.2 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 206.0 | 0.8 | 15.6 | 25.6 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 17.6 | 186.2 | 21.0 | 25.2 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 35.2 | 0.6 | 203.2 | 11.0 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 23.0 | 12.2 | 6.2 | 208.6 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 190.4 | 2.6 | 25.4 | 29.6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 9.4 | 202.4 | 17.8 | 20.4 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 29.6 | 1.2 | 205.6 | 13.6 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 34.6 | 16.8 | 4.6 | 194.0 |
| six-head small ResNet, SGD, UPGrad | Baco | 210.0 | 5.0 | 14.2 | 18.8 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 11.6 | 207.2 | 12.4 | 18.8 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 13.4 | 1.6 | 222.6 | 12.4 |
| six-head small ResNet, SGD, UPGrad | Vidal | 28.0 | 23.8 | 6.6 | 191.6 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.613 ± 0.009 | 0.816 ± 0.063 | 0.543 ± 0.021 | 0.381 ± 0.011 | 0.519 ± 0.022 |
| six-head small ResNet, SGD, MGDA | 0.678 ± 0.015 | 0.551 ± 0.091 | 0.722 ± 0.029 | 0.404 ± 0.025 | 0.465 ± 0.049 |
| six-head small ResNet, SGD, MGDA-GN | 0.680 ± 0.017 | 0.696 ± 0.115 | 0.675 ± 0.055 | 0.425 ± 0.014 | 0.525 ± 0.038 |
| six-head small ResNet, SGD, MGDA-LN | 0.638 ± 0.015 | 0.766 ± 0.057 | 0.594 ± 0.037 | 0.395 ± 0.010 | 0.521 ± 0.014 |
| six-head small ResNet, SGD, MGDA-LGN | 0.664 ± 0.020 | 0.648 ± 0.089 | 0.669 ± 0.055 | 0.404 ± 0.012 | 0.496 ± 0.025 |
| six-head small ResNet, SGD, UPGrad | 0.655 ± 0.012 | 0.787 ± 0.046 | 0.609 ± 0.024 | 0.410 ± 0.010 | 0.539 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 209.0 | 47.0 | 339.0 | 403.0 |
| six-head small ResNet, SGD, MGDA | 141.0 | 115.0 | 206.4 | 535.6 |
| six-head small ResNet, SGD, MGDA-GN | 178.2 | 77.8 | 241.2 | 500.8 |
| six-head small ResNet, SGD, MGDA-LN | 196.2 | 59.8 | 301.0 | 441.0 |
| six-head small ResNet, SGD, MGDA-LGN | 166.0 | 90.0 | 245.8 | 496.2 |
| six-head small ResNet, SGD, UPGrad | 201.6 | 54.4 | 290.0 | 452.0 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.640 ± 0.017 | 0.577 ± 0.054 | 0.751 ± 0.061 | 0.806 ± 0.029 | 0.671 ± 0.030 |
| six-head small ResNet, SGD, MGDA | 0.658 ± 0.019 | 0.669 ± 0.066 | 0.638 ± 0.064 | 0.767 ± 0.017 | 0.712 ± 0.033 |
| six-head small ResNet, SGD, MGDA-GN | 0.665 ± 0.020 | 0.645 ± 0.060 | 0.701 ± 0.075 | 0.794 ± 0.027 | 0.710 ± 0.029 |
| six-head small ResNet, SGD, MGDA-LN | 0.653 ± 0.020 | 0.629 ± 0.049 | 0.695 ± 0.050 | 0.786 ± 0.020 | 0.698 ± 0.027 |
| six-head small ResNet, SGD, MGDA-LGN | 0.648 ± 0.022 | 0.608 ± 0.050 | 0.719 ± 0.041 | 0.793 ± 0.016 | 0.687 ± 0.030 |
| six-head small ResNet, SGD, UPGrad | 0.658 ± 0.007 | 0.603 ± 0.023 | 0.755 ± 0.037 | 0.813 ± 0.019 | 0.692 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 367.8 | 269.2 | 90.0 | 271.0 |
| six-head small ResNet, SGD, MGDA | 426.0 | 211.0 | 130.8 | 230.2 |
| six-head small ResNet, SGD, MGDA-GN | 410.6 | 226.4 | 108.0 | 253.0 |
| six-head small ResNet, SGD, MGDA-LN | 400.8 | 236.2 | 110.0 | 251.0 |
| six-head small ResNet, SGD, MGDA-LGN | 387.6 | 249.4 | 101.6 | 259.4 |
| six-head small ResNet, SGD, UPGrad | 384.2 | 252.8 | 88.6 | 272.4 |
