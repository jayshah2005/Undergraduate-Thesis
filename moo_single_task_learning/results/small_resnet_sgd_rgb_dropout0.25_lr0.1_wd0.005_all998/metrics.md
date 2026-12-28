# Six-head CNN (MOO): small ResNet, SGD, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, LS | 0.373 ± 0.047 |
| six-head small ResNet, SGD, MGDA | 0.726 ± 0.025 |
| six-head small ResNet, SGD, MGDA-GN | 0.729 ± 0.008 |
| six-head small ResNet, SGD, MGDA-LN | 0.739 ± 0.010 |
| six-head small ResNet, SGD, MGDA-LGN | 0.753 ± 0.027 |
| six-head small ResNet, SGD, UPGrad | 0.737 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.132 ± 0.156 | 0.427 ± 0.327 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.419 ± 0.118 | 0.612 ± 0.349 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.474 ± 0.259 | 0.369 ± 0.050 |
| six-head small ResNet, SGD, LS | Vidal | 0.464 ± 0.313 | 0.413 ± 0.104 |
| six-head small ResNet, SGD, MGDA | Baco | 0.777 ± 0.036 | 0.564 ± 0.044 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.618 ± 0.039 | 0.972 ± 0.022 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.743 ± 0.034 | 0.746 ± 0.059 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.764 ± 0.031 | 0.780 ± 0.047 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.724 ± 0.117 | 0.589 ± 0.048 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.722 ± 0.057 | 0.926 ± 0.019 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.724 ± 0.076 | 0.750 ± 0.066 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.747 ± 0.060 | 0.750 ± 0.035 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.681 ± 0.123 | 0.639 ± 0.103 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.737 ± 0.080 | 0.875 ± 0.074 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.781 ± 0.084 | 0.775 ± 0.120 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.758 ± 0.039 | 0.759 ± 0.047 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.740 ± 0.034 | 0.614 ± 0.063 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.744 ± 0.028 | 0.922 ± 0.053 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.728 ± 0.032 | 0.827 ± 0.048 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.799 ± 0.053 | 0.730 ± 0.029 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.634 ± 0.104 | 0.620 ± 0.081 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.718 ± 0.084 | 0.855 ± 0.067 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.786 ± 0.075 | 0.761 ± 0.055 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.810 ± 0.071 | 0.754 ± 0.046 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 32.8 | 47.0 | 87.2 | 81.0 |
| six-head small ResNet, SGD, LS | Cab Franc | 25.8 | 104.8 | 65.8 | 53.6 |
| six-head small ResNet, SGD, LS | Chardonnay | 32.6 | 35.8 | 118.4 | 63.2 |
| six-head small ResNet, SGD, LS | Vidal | 35.0 | 46.6 | 52.4 | 116.0 |
| six-head small ResNet, SGD, MGDA | Baco | 192.8 | 0.8 | 34.0 | 20.4 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 46.0 | 154.6 | 23.4 | 26.0 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 55.6 | 0.6 | 185.8 | 8.0 |
| six-head small ResNet, SGD, MGDA | Vidal | 49.0 | 3.2 | 6.8 | 191.0 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 179.6 | 1.8 | 34.8 | 31.8 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 26.8 | 180.6 | 24.2 | 18.4 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 55.8 | 0.6 | 181.0 | 12.6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 46.0 | 12.2 | 5.0 | 186.8 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 169.0 | 8.6 | 36.0 | 34.4 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 30.0 | 184.2 | 19.0 | 16.8 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 43.4 | 1.6 | 195.2 | 9.8 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 32.4 | 18.4 | 9.8 | 189.4 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 183.4 | 4.2 | 22.6 | 37.8 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 25.8 | 186.0 | 13.8 | 24.4 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 54.6 | 1.4 | 182.0 | 12.0 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 37.0 | 10.6 | 2.6 | 199.8 |
| six-head small ResNet, SGD, UPGrad | Baco | 157.2 | 15.6 | 39.0 | 36.2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 29.8 | 179.6 | 20.4 | 20.2 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 41.6 | 1.0 | 196.4 | 11.0 |
| six-head small ResNet, SGD, UPGrad | Vidal | 28.2 | 15.0 | 4.2 | 202.6 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.478 ± 0.078 | 0.754 ± 0.169 | 0.383 ± 0.162 | 0.298 ± 0.011 | 0.423 ± 0.018 |
| six-head small ResNet, SGD, MGDA | 0.661 ± 0.027 | 0.610 ± 0.058 | 0.678 ± 0.042 | 0.396 ± 0.028 | 0.480 ± 0.030 |
| six-head small ResNet, SGD, MGDA-GN | 0.633 ± 0.019 | 0.725 ± 0.042 | 0.601 ± 0.023 | 0.386 ± 0.018 | 0.503 ± 0.024 |
| six-head small ResNet, SGD, MGDA-LN | 0.661 ± 0.010 | 0.607 ± 0.104 | 0.679 ± 0.042 | 0.394 ± 0.016 | 0.476 ± 0.041 |
| six-head small ResNet, SGD, MGDA-LGN | 0.639 ± 0.036 | 0.714 ± 0.119 | 0.613 ± 0.084 | 0.391 ± 0.020 | 0.502 ± 0.031 |
| six-head small ResNet, SGD, UPGrad | 0.592 ± 0.032 | 0.749 ± 0.080 | 0.538 ± 0.054 | 0.359 ± 0.024 | 0.485 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 193.0 | 63.0 | 458.0 | 284.0 |
| six-head small ResNet, SGD, MGDA | 156.2 | 99.8 | 238.8 | 503.2 |
| six-head small ResNet, SGD, MGDA-GN | 185.6 | 70.4 | 295.8 | 446.2 |
| six-head small ResNet, SGD, MGDA-LN | 155.4 | 100.6 | 238.0 | 504.0 |
| six-head small ResNet, SGD, MGDA-LGN | 182.8 | 73.2 | 287.0 | 455.0 |
| six-head small ResNet, SGD, UPGrad | 191.8 | 64.2 | 343.0 | 399.0 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.543 ± 0.054 | 0.492 ± 0.175 | 0.633 ± 0.190 | 0.711 ± 0.049 | 0.564 ± 0.118 |
| six-head small ResNet, SGD, MGDA | 0.611 ± 0.022 | 0.602 ± 0.052 | 0.627 ± 0.052 | 0.741 ± 0.016 | 0.663 ± 0.031 |
| six-head small ResNet, SGD, MGDA-GN | 0.646 ± 0.037 | 0.588 ± 0.111 | 0.749 ± 0.100 | 0.811 ± 0.034 | 0.675 ± 0.061 |
| six-head small ResNet, SGD, MGDA-LN | 0.639 ± 0.037 | 0.602 ± 0.092 | 0.704 ± 0.065 | 0.784 ± 0.014 | 0.677 ± 0.055 |
| six-head small ResNet, SGD, MGDA-LGN | 0.640 ± 0.020 | 0.640 ± 0.084 | 0.639 ± 0.102 | 0.761 ± 0.029 | 0.692 ± 0.037 |
| six-head small ResNet, SGD, UPGrad | 0.638 ± 0.030 | 0.583 ± 0.082 | 0.735 ± 0.063 | 0.797 ± 0.016 | 0.670 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 313.4 | 323.6 | 132.6 | 228.4 |
| six-head small ResNet, SGD, MGDA | 383.6 | 253.4 | 134.6 | 226.4 |
| six-head small ResNet, SGD, MGDA-GN | 374.6 | 262.4 | 90.6 | 270.4 |
| six-head small ResNet, SGD, MGDA-LN | 383.6 | 253.4 | 106.8 | 254.2 |
| six-head small ResNet, SGD, MGDA-LGN | 407.6 | 229.4 | 130.2 | 230.8 |
| six-head small ResNet, SGD, UPGrad | 371.2 | 265.8 | 95.8 | 265.2 |
