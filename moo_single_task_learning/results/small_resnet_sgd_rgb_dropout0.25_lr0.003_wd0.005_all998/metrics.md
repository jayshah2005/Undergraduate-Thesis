# Six-head CNN (MOO): small ResNet, SGD, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, LS | 0.860 ± 0.013 |
| six-head small ResNet, SGD, MGDA | 0.839 ± 0.018 |
| six-head small ResNet, SGD, MGDA-GN | 0.852 ± 0.013 |
| six-head small ResNet, SGD, MGDA-LN | 0.821 ± 0.022 |
| six-head small ResNet, SGD, MGDA-LGN | 0.859 ± 0.009 |
| six-head small ResNet, SGD, UPGrad | 0.888 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.877 ± 0.032 | 0.906 ± 0.022 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.862 ± 0.013 | 0.870 ± 0.047 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.938 ± 0.015 | 0.851 ± 0.025 |
| six-head small ResNet, SGD, LS | Vidal | 0.760 ± 0.078 | 0.814 ± 0.040 |
| six-head small ResNet, SGD, MGDA | Baco | 0.865 ± 0.055 | 0.773 ± 0.053 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.810 ± 0.024 | 0.911 ± 0.072 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.849 ± 0.015 | 0.867 ± 0.043 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.833 ± 0.036 | 0.832 ± 0.014 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.848 ± 0.047 | 0.799 ± 0.034 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.830 ± 0.030 | 0.942 ± 0.019 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.878 ± 0.029 | 0.836 ± 0.041 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.852 ± 0.031 | 0.849 ± 0.011 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.888 ± 0.044 | 0.730 ± 0.062 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.768 ± 0.030 | 0.947 ± 0.028 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.852 ± 0.027 | 0.828 ± 0.053 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.778 ± 0.056 | 0.836 ± 0.037 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.902 ± 0.034 | 0.819 ± 0.032 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.823 ± 0.023 | 0.909 ± 0.037 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.893 ± 0.020 | 0.891 ± 0.036 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.818 ± 0.038 | 0.830 ± 0.017 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.900 ± 0.052 | 0.907 ± 0.031 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.882 ± 0.022 | 0.900 ± 0.034 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.948 ± 0.014 | 0.885 ± 0.043 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.822 ± 0.032 | 0.861 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 217.6 | 0.8 | 16.6 | 13.0 |
| six-head small ResNet, SGD, LS | Cab Franc | 4.4 | 215.6 | 9.2 | 20.8 |
| six-head small ResNet, SGD, LS | Chardonnay | 5.8 | 0.0 | 234.6 | 9.6 |
| six-head small ResNet, SGD, LS | Vidal | 12.4 | 32.0 | 15.6 | 190.0 |
| six-head small ResNet, SGD, MGDA | Baco | 214.6 | 7.0 | 13.4 | 13.0 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 13.6 | 202.6 | 13.6 | 20.2 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 27.8 | 1.0 | 212.2 | 9.0 |
| six-head small ResNet, SGD, MGDA | Vidal | 22.8 | 13.0 | 6.0 | 208.2 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 210.2 | 1.2 | 24.8 | 11.8 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 13.4 | 207.6 | 10.6 | 18.4 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 22.8 | 0.0 | 219.4 | 7.8 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 17.0 | 11.8 | 8.2 | 213.0 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 220.2 | 1.4 | 17.0 | 9.4 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 15.8 | 192.0 | 20.4 | 21.8 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 29.0 | 1.0 | 213.0 | 7.0 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 39.0 | 8.6 | 7.8 | 194.6 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 223.8 | 0.4 | 12.6 | 11.2 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 13.2 | 205.8 | 9.2 | 21.8 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 17.8 | 0.0 | 223.2 | 9.0 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 18.8 | 20.6 | 6.0 | 204.6 |
| six-head small ResNet, SGD, UPGrad | Baco | 223.2 | 4.2 | 14.6 | 6.0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 2.6 | 220.4 | 7.6 | 19.4 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 4.4 | 0.8 | 237.0 | 7.8 |
| six-head small ResNet, SGD, UPGrad | Vidal | 16.0 | 19.6 | 9.0 | 205.4 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.641 ± 0.012 | 0.854 ± 0.013 | 0.567 ± 0.021 | 0.405 ± 0.008 | 0.549 ± 0.006 |
| six-head small ResNet, SGD, MGDA | 0.675 ± 0.003 | 0.537 ± 0.072 | 0.722 ± 0.022 | 0.399 ± 0.016 | 0.457 ± 0.038 |
| six-head small ResNet, SGD, MGDA-GN | 0.675 ± 0.008 | 0.739 ± 0.057 | 0.652 ± 0.018 | 0.423 ± 0.011 | 0.538 ± 0.022 |
| six-head small ResNet, SGD, MGDA-LN | 0.671 ± 0.012 | 0.786 ± 0.051 | 0.631 ± 0.022 | 0.424 ± 0.012 | 0.550 ± 0.020 |
| six-head small ResNet, SGD, MGDA-LGN | 0.675 ± 0.007 | 0.778 ± 0.042 | 0.639 ± 0.015 | 0.426 ± 0.008 | 0.551 ± 0.016 |
| six-head small ResNet, SGD, UPGrad | 0.657 ± 0.009 | 0.816 ± 0.026 | 0.602 ± 0.013 | 0.414 ± 0.008 | 0.549 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 218.6 | 37.4 | 321.2 | 420.8 |
| six-head small ResNet, SGD, MGDA | 137.6 | 118.4 | 206.2 | 535.8 |
| six-head small ResNet, SGD, MGDA-GN | 189.2 | 66.8 | 258.0 | 484.0 |
| six-head small ResNet, SGD, MGDA-LN | 201.2 | 54.8 | 273.8 | 468.2 |
| six-head small ResNet, SGD, MGDA-LGN | 199.2 | 56.8 | 268.0 | 474.0 |
| six-head small ResNet, SGD, UPGrad | 208.8 | 47.2 | 295.4 | 446.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.656 ± 0.017 | 0.578 ± 0.040 | 0.794 ± 0.027 | 0.833 ± 0.010 | 0.681 ± 0.026 |
| six-head small ResNet, SGD, MGDA | 0.674 ± 0.027 | 0.662 ± 0.081 | 0.695 ± 0.074 | 0.795 ± 0.020 | 0.719 ± 0.041 |
| six-head small ResNet, SGD, MGDA-GN | 0.678 ± 0.011 | 0.640 ± 0.030 | 0.746 ± 0.030 | 0.817 ± 0.012 | 0.717 ± 0.016 |
| six-head small ResNet, SGD, MGDA-LN | 0.646 ± 0.019 | 0.568 ± 0.037 | 0.785 ± 0.035 | 0.824 ± 0.019 | 0.672 ± 0.026 |
| six-head small ResNet, SGD, MGDA-LGN | 0.664 ± 0.014 | 0.598 ± 0.029 | 0.781 ± 0.023 | 0.828 ± 0.011 | 0.694 ± 0.019 |
| six-head small ResNet, SGD, UPGrad | 0.673 ± 0.010 | 0.633 ± 0.026 | 0.743 ± 0.040 | 0.814 ± 0.019 | 0.711 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 368.0 | 269.0 | 74.2 | 286.8 |
| six-head small ResNet, SGD, MGDA | 421.6 | 215.4 | 110.0 | 251.0 |
| six-head small ResNet, SGD, MGDA-GN | 407.4 | 229.6 | 91.6 | 269.4 |
| six-head small ResNet, SGD, MGDA-LN | 361.8 | 275.2 | 77.6 | 283.4 |
| six-head small ResNet, SGD, MGDA-LGN | 380.8 | 256.2 | 79.0 | 282.0 |
| six-head small ResNet, SGD, UPGrad | 403.0 | 234.0 | 92.8 | 268.2 |
