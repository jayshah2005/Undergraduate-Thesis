# Six-head CNN (MOO): small ResNet, SGD, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, MGDA-LN | 0.827 ± 0.020 |
| six-head small ResNet, SGD, MGDA-LGN | 0.854 ± 0.005 |
| six-head small ResNet, SGD, UPGrad | 0.878 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.833 ± 0.037 | 0.772 ± 0.056 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.779 ± 0.027 | 0.941 ± 0.025 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.856 ± 0.018 | 0.802 ± 0.035 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.839 ± 0.032 | 0.823 ± 0.014 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.878 ± 0.033 | 0.821 ± 0.016 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.818 ± 0.024 | 0.912 ± 0.016 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.896 ± 0.021 | 0.867 ± 0.024 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.822 ± 0.025 | 0.823 ± 0.015 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.896 ± 0.033 | 0.884 ± 0.039 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.878 ± 0.032 | 0.894 ± 0.036 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.939 ± 0.025 | 0.871 ± 0.020 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.799 ± 0.021 | 0.864 ± 0.041 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | Baco | 206.6 | 2.2 | 27.0 | 12.2 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 12.8 | 194.8 | 18.6 | 23.8 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 26.6 | 0.4 | 214.0 | 9.0 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 22.6 | 9.8 | 7.8 | 209.8 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 217.8 | 1.6 | 14.8 | 13.8 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 11.6 | 204.6 | 10.4 | 23.4 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 18.8 | 0.2 | 224.0 | 7.0 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 17.4 | 18.0 | 9.2 | 205.4 |
| six-head small ResNet, SGD, UPGrad | Baco | 222.2 | 5.6 | 12.4 | 7.8 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 6.0 | 219.4 | 9.0 | 15.6 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 6.2 | 0.8 | 234.8 | 8.2 |
| six-head small ResNet, SGD, UPGrad | Vidal | 17.0 | 19.8 | 13.4 | 199.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | 0.667 ± 0.009 | 0.739 ± 0.050 | 0.642 ± 0.015 | 0.416 ± 0.012 | 0.532 ± 0.021 |
| six-head small ResNet, SGD, MGDA-LGN | 0.666 ± 0.007 | 0.733 ± 0.046 | 0.642 ± 0.013 | 0.414 ± 0.010 | 0.529 ± 0.019 |
| six-head small ResNet, SGD, UPGrad | 0.648 ± 0.005 | 0.849 ± 0.038 | 0.579 ± 0.016 | 0.410 ± 0.004 | 0.553 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | 189.2 | 66.8 | 265.4 | 476.6 |
| six-head small ResNet, SGD, MGDA-LGN | 187.6 | 68.4 | 265.4 | 476.6 |
| six-head small ResNet, SGD, UPGrad | 217.4 | 38.6 | 312.4 | 429.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | 0.671 ± 0.016 | 0.644 ± 0.042 | 0.718 ± 0.037 | 0.802 ± 0.012 | 0.713 ± 0.023 |
| six-head small ResNet, SGD, MGDA-LGN | 0.663 ± 0.009 | 0.605 ± 0.017 | 0.764 ± 0.022 | 0.819 ± 0.011 | 0.696 ± 0.011 |
| six-head small ResNet, SGD, UPGrad | 0.673 ± 0.010 | 0.610 ± 0.026 | 0.785 ± 0.028 | 0.834 ± 0.013 | 0.704 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LN | 410.0 | 227.0 | 101.8 | 259.2 |
| six-head small ResNet, SGD, MGDA-LGN | 385.4 | 251.6 | 85.2 | 275.8 |
| six-head small ResNet, SGD, UPGrad | 388.4 | 248.6 | 77.6 | 283.4 |
