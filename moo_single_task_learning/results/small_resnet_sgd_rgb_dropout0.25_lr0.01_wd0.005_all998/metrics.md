# Six-head CNN (MOO): small ResNet, SGD, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, LS | 0.830 ± 0.027 |
| six-head small ResNet, SGD, MGDA | 0.812 ± 0.016 |
| six-head small ResNet, SGD, MGDA-GN | 0.833 ± 0.013 |
| six-head small ResNet, SGD, MGDA-LN | 0.832 ± 0.020 |
| six-head small ResNet, SGD, MGDA-LGN | 0.837 ± 0.018 |
| six-head small ResNet, SGD, UPGrad | 0.863 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.769 ± 0.095 | 0.845 ± 0.040 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.834 ± 0.032 | 0.877 ± 0.073 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.902 ± 0.012 | 0.833 ± 0.060 |
| six-head small ResNet, SGD, LS | Vidal | 0.815 ± 0.089 | 0.782 ± 0.029 |
| six-head small ResNet, SGD, MGDA | Baco | 0.803 ± 0.035 | 0.754 ± 0.069 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.802 ± 0.042 | 0.900 ± 0.033 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.835 ± 0.046 | 0.798 ± 0.053 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.808 ± 0.023 | 0.822 ± 0.035 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.877 ± 0.044 | 0.764 ± 0.051 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.800 ± 0.015 | 0.934 ± 0.050 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.857 ± 0.011 | 0.838 ± 0.030 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.801 ± 0.010 | 0.831 ± 0.034 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.883 ± 0.046 | 0.768 ± 0.055 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.781 ± 0.029 | 0.931 ± 0.042 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.858 ± 0.029 | 0.849 ± 0.047 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.805 ± 0.032 | 0.811 ± 0.028 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.831 ± 0.050 | 0.815 ± 0.017 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.816 ± 0.027 | 0.904 ± 0.036 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.882 ± 0.017 | 0.831 ± 0.052 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.820 ± 0.031 | 0.811 ± 0.020 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.867 ± 0.053 | 0.903 ± 0.050 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.851 ± 0.024 | 0.870 ± 0.043 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.928 ± 0.023 | 0.880 ± 0.066 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.807 ± 0.056 | 0.810 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 190.8 | 7.4 | 28.0 | 21.8 |
| six-head small ResNet, SGD, LS | Cab Franc | 7.2 | 208.6 | 10.4 | 23.8 |
| six-head small ResNet, SGD, LS | Chardonnay | 12.8 | 1.0 | 225.4 | 10.8 |
| six-head small ResNet, SGD, LS | Vidal | 15.4 | 22.6 | 8.2 | 203.8 |
| six-head small ResNet, SGD, MGDA | Baco | 199.2 | 3.0 | 29.4 | 16.4 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 13.6 | 200.4 | 18.6 | 17.4 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 31.0 | 0.0 | 208.8 | 10.2 |
| six-head small ResNet, SGD, MGDA | Vidal | 22.8 | 19.6 | 5.6 | 202.0 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 217.4 | 3.6 | 15.6 | 11.4 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 12.8 | 200.0 | 15.8 | 21.4 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 27.2 | 0.2 | 214.2 | 8.4 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 28.4 | 11.0 | 10.4 | 200.2 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 219.0 | 1.4 | 11.8 | 15.8 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 16.8 | 195.2 | 15.6 | 22.4 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 25.6 | 0.6 | 214.6 | 9.2 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 24.8 | 12.8 | 11.2 | 201.2 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 206.2 | 1.8 | 24.0 | 16.0 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 10.2 | 204.0 | 16.0 | 19.8 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 16.8 | 0.6 | 220.4 | 12.2 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 20.0 | 19.4 | 5.6 | 205.0 |
| six-head small ResNet, SGD, UPGrad | Baco | 215.0 | 2.8 | 15.4 | 14.8 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 4.8 | 212.8 | 7.8 | 24.6 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 8.2 | 1.2 | 232.0 | 8.6 |
| six-head small ResNet, SGD, UPGrad | Vidal | 10.4 | 28.2 | 9.6 | 201.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.646 ± 0.019 | 0.849 ± 0.033 | 0.576 ± 0.035 | 0.409 ± 0.013 | 0.552 ± 0.008 |
| six-head small ResNet, SGD, MGDA | 0.660 ± 0.017 | 0.577 ± 0.125 | 0.688 ± 0.048 | 0.388 ± 0.024 | 0.461 ± 0.054 |
| six-head small ResNet, SGD, MGDA-GN | 0.671 ± 0.004 | 0.761 ± 0.051 | 0.640 ± 0.016 | 0.422 ± 0.007 | 0.542 ± 0.019 |
| six-head small ResNet, SGD, MGDA-LN | 0.659 ± 0.013 | 0.731 ± 0.058 | 0.634 ± 0.024 | 0.408 ± 0.014 | 0.523 ± 0.023 |
| six-head small ResNet, SGD, MGDA-LGN | 0.675 ± 0.024 | 0.727 ± 0.063 | 0.657 ± 0.039 | 0.423 ± 0.023 | 0.534 ± 0.027 |
| six-head small ResNet, SGD, UPGrad | 0.669 ± 0.014 | 0.805 ± 0.041 | 0.622 ± 0.030 | 0.424 ± 0.010 | 0.555 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 217.4 | 38.6 | 314.4 | 427.6 |
| six-head small ResNet, SGD, MGDA | 147.8 | 108.2 | 231.6 | 510.4 |
| six-head small ResNet, SGD, MGDA-GN | 194.8 | 61.2 | 266.8 | 475.2 |
| six-head small ResNet, SGD, MGDA-LN | 187.2 | 68.8 | 271.6 | 470.4 |
| six-head small ResNet, SGD, MGDA-LGN | 186.2 | 69.8 | 254.6 | 487.4 |
| six-head small ResNet, SGD, UPGrad | 206.0 | 50.0 | 280.4 | 461.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.652 ± 0.018 | 0.586 ± 0.040 | 0.769 ± 0.037 | 0.818 ± 0.018 | 0.682 ± 0.026 |
| six-head small ResNet, SGD, MGDA | 0.659 ± 0.031 | 0.631 ± 0.094 | 0.708 ± 0.099 | 0.797 ± 0.034 | 0.700 ± 0.048 |
| six-head small ResNet, SGD, MGDA-GN | 0.667 ± 0.010 | 0.627 ± 0.027 | 0.738 ± 0.032 | 0.809 ± 0.014 | 0.706 ± 0.014 |
| six-head small ResNet, SGD, MGDA-LN | 0.659 ± 0.011 | 0.604 ± 0.021 | 0.755 ± 0.024 | 0.813 ± 0.013 | 0.693 ± 0.014 |
| six-head small ResNet, SGD, MGDA-LGN | 0.661 ± 0.012 | 0.600 ± 0.025 | 0.768 ± 0.015 | 0.821 ± 0.006 | 0.693 ± 0.016 |
| six-head small ResNet, SGD, UPGrad | 0.670 ± 0.017 | 0.624 ± 0.054 | 0.751 ± 0.052 | 0.817 ± 0.021 | 0.706 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 373.0 | 264.0 | 83.4 | 277.6 |
| six-head small ResNet, SGD, MGDA | 402.0 | 235.0 | 105.4 | 255.6 |
| six-head small ResNet, SGD, MGDA-GN | 399.6 | 237.4 | 94.6 | 266.4 |
| six-head small ResNet, SGD, MGDA-LN | 384.8 | 252.2 | 88.4 | 272.6 |
| six-head small ResNet, SGD, MGDA-LGN | 382.0 | 255.0 | 83.6 | 277.4 |
| six-head small ResNet, SGD, UPGrad | 397.6 | 239.4 | 89.8 | 271.2 |
