# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, LS | 0.522 ± 0.054 |
| six-head small ResNet, SGD, MGDA | 0.794 ± 0.047 |
| six-head small ResNet, SGD, MGDA-GN | 0.793 ± 0.037 |
| six-head small ResNet, SGD, MGDA-LN | 0.812 ± 0.041 |
| six-head small ResNet, SGD, MGDA-LGN | 0.803 ± 0.040 |
| six-head small ResNet, SGD, UPGrad | 0.824 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.704 ± 0.086 | 0.671 ± 0.075 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.461 ± 0.105 | 0.762 ± 0.251 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.600 ± 0.227 | 0.433 ± 0.121 |
| six-head small ResNet, SGD, LS | Vidal | 0.326 ± 0.230 | 0.437 ± 0.152 |
| six-head small ResNet, SGD, MGDA | Baco | 0.892 ± 0.040 | 0.895 ± 0.045 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.707 ± 0.117 | 0.789 ± 0.092 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.859 ± 0.042 | 0.937 ± 0.051 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.720 ± 0.111 | 0.615 ± 0.072 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.888 ± 0.102 | 0.911 ± 0.078 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.694 ± 0.118 | 0.764 ± 0.083 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.913 ± 0.084 | 0.909 ± 0.096 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.677 ± 0.126 | 0.628 ± 0.040 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.872 ± 0.067 | 0.936 ± 0.065 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.680 ± 0.059 | 0.839 ± 0.075 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.945 ± 0.027 | 0.844 ± 0.063 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.752 ± 0.106 | 0.677 ± 0.081 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.909 ± 0.067 | 0.878 ± 0.087 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.738 ± 0.101 | 0.823 ± 0.052 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.900 ± 0.049 | 0.877 ± 0.072 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.664 ± 0.112 | 0.646 ± 0.072 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.906 ± 0.054 | 0.914 ± 0.048 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.673 ± 0.053 | 0.833 ± 0.067 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.938 ± 0.023 | 0.920 ± 0.055 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.779 ± 0.014 | 0.668 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 174.6 | 10.2 | 41.0 | 22.2 |
| six-head small ResNet, SGD, LS | Cab Franc | 12.6 | 115.2 | 69.6 | 52.6 |
| six-head small ResNet, SGD, LS | Chardonnay | 25.4 | 22.0 | 150.0 | 52.6 |
| six-head small ResNet, SGD, LS | Vidal | 51.8 | 24.0 | 92.6 | 81.6 |
| six-head small ResNet, SGD, MGDA | Baco | 221.2 | 0.0 | 0.6 | 26.2 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.6 | 176.8 | 8.8 | 63.8 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1.2 | 9.2 | 214.8 | 24.8 |
| six-head small ResNet, SGD, MGDA | Vidal | 24.4 | 40.0 | 5.6 | 180.0 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 220.2 | 0.0 | 9.4 | 18.4 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 1.6 | 173.6 | 5.6 | 69.2 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.2 | 10.0 | 228.2 | 11.6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 22.4 | 48.2 | 10.2 | 169.2 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 216.2 | 0.4 | 5.6 | 25.8 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 3.2 | 170.0 | 19.4 | 57.4 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.6 | 3.8 | 236.2 | 9.4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 11.6 | 30.6 | 19.8 | 188.0 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 225.4 | 0.4 | 3.0 | 19.2 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.0 | 184.6 | 10.0 | 55.4 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1.4 | 6.8 | 225.0 | 16.8 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 30.8 | 33.6 | 19.6 | 166.0 |
| six-head small ResNet, SGD, UPGrad | Baco | 224.8 | 0.0 | 2.2 | 21.0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1.8 | 168.2 | 13.6 | 66.4 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 1.0 | 3.8 | 234.6 | 10.6 |
| six-head small ResNet, SGD, UPGrad | Vidal | 18.6 | 31.2 | 5.4 | 194.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.566 ± 0.088 | 0.609 ± 0.263 | 0.551 ± 0.206 | 0.328 ± 0.032 | 0.398 ± 0.086 |
| six-head small ResNet, SGD, MGDA | 0.692 ± 0.015 | 0.523 ± 0.165 | 0.750 ± 0.044 | 0.414 ± 0.037 | 0.457 ± 0.084 |
| six-head small ResNet, SGD, MGDA-GN | 0.700 ± 0.016 | 0.660 ± 0.073 | 0.714 ± 0.031 | 0.443 ± 0.019 | 0.529 ± 0.032 |
| six-head small ResNet, SGD, MGDA-LN | 0.632 ± 0.057 | 0.707 ± 0.126 | 0.606 ± 0.106 | 0.387 ± 0.044 | 0.496 ± 0.042 |
| six-head small ResNet, SGD, MGDA-LGN | 0.664 ± 0.028 | 0.698 ± 0.038 | 0.653 ± 0.037 | 0.410 ± 0.027 | 0.516 ± 0.027 |
| six-head small ResNet, SGD, UPGrad | 0.675 ± 0.016 | 0.769 ± 0.091 | 0.642 ± 0.037 | 0.425 ± 0.016 | 0.547 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 155.8 | 100.2 | 333.4 | 408.6 |
| six-head small ResNet, SGD, MGDA | 133.8 | 122.2 | 185.2 | 556.8 |
| six-head small ResNet, SGD, MGDA-GN | 169.0 | 87.0 | 212.2 | 529.8 |
| six-head small ResNet, SGD, MGDA-LN | 181.0 | 75.0 | 292.6 | 449.4 |
| six-head small ResNet, SGD, MGDA-LGN | 178.6 | 77.4 | 257.8 | 484.2 |
| six-head small ResNet, SGD, UPGrad | 196.8 | 59.2 | 265.4 | 476.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.548 ± 0.055 | 0.492 ± 0.148 | 0.648 ± 0.126 | 0.713 ± 0.034 | 0.571 ± 0.105 |
| six-head small ResNet, SGD, MGDA | 0.650 ± 0.005 | 0.731 ± 0.063 | 0.506 ± 0.106 | 0.726 ± 0.029 | 0.726 ± 0.019 |
| six-head small ResNet, SGD, MGDA-GN | 0.662 ± 0.026 | 0.655 ± 0.109 | 0.674 ± 0.126 | 0.788 ± 0.046 | 0.708 ± 0.052 |
| six-head small ResNet, SGD, MGDA-LN | 0.650 ± 0.029 | 0.634 ± 0.043 | 0.678 ± 0.065 | 0.778 ± 0.033 | 0.698 ± 0.029 |
| six-head small ResNet, SGD, MGDA-LGN | 0.654 ± 0.030 | 0.654 ± 0.054 | 0.654 ± 0.091 | 0.772 ± 0.036 | 0.706 ± 0.031 |
| six-head small ResNet, SGD, UPGrad | 0.641 ± 0.032 | 0.556 ± 0.059 | 0.792 ± 0.029 | 0.825 ± 0.016 | 0.663 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 313.4 | 323.6 | 127.0 | 234.0 |
| six-head small ResNet, SGD, MGDA | 465.8 | 171.2 | 178.4 | 182.6 |
| six-head small ResNet, SGD, MGDA-GN | 417.4 | 219.6 | 117.6 | 243.4 |
| six-head small ResNet, SGD, MGDA-LN | 404.0 | 233.0 | 116.2 | 244.8 |
| six-head small ResNet, SGD, MGDA-LGN | 416.6 | 220.4 | 124.8 | 236.2 |
| six-head small ResNet, SGD, UPGrad | 354.2 | 282.8 | 75.0 | 286.0 |
