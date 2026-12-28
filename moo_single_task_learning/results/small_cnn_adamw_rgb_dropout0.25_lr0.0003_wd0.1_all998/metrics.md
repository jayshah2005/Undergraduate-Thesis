# Six-head CNN (MOO): CNN, AdamW, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, AdamW, LS | 0.880 ± 0.011 |
| six-head CNN, AdamW, MGDA | 0.832 ± 0.011 |
| six-head CNN, AdamW, MGDA-GN | 0.831 ± 0.007 |
| six-head CNN, AdamW, MGDA-LN | 0.840 ± 0.009 |
| six-head CNN, AdamW, MGDA-LGN | 0.851 ± 0.009 |
| six-head CNN, AdamW, UPGrad | 0.867 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.937 ± 0.017 | 0.904 ± 0.038 |
| six-head CNN, AdamW, LS | Cab Franc | 0.876 ± 0.017 | 0.855 ± 0.040 |
| six-head CNN, AdamW, LS | Chardonnay | 0.930 ± 0.019 | 0.903 ± 0.019 |
| six-head CNN, AdamW, LS | Vidal | 0.778 ± 0.045 | 0.861 ± 0.020 |
| six-head CNN, AdamW, MGDA | Baco | 0.883 ± 0.012 | 0.747 ± 0.032 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.817 ± 0.026 | 0.899 ± 0.027 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.830 ± 0.018 | 0.839 ± 0.043 |
| six-head CNN, AdamW, MGDA | Vidal | 0.799 ± 0.046 | 0.873 ± 0.015 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.873 ± 0.032 | 0.774 ± 0.020 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.834 ± 0.034 | 0.850 ± 0.015 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.842 ± 0.027 | 0.860 ± 0.032 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.773 ± 0.033 | 0.852 ± 0.013 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.840 ± 0.022 | 0.808 ± 0.024 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.835 ± 0.022 | 0.867 ± 0.038 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.851 ± 0.032 | 0.858 ± 0.030 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.836 ± 0.049 | 0.836 ± 0.026 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.901 ± 0.029 | 0.809 ± 0.035 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.841 ± 0.021 | 0.879 ± 0.025 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.859 ± 0.008 | 0.880 ± 0.010 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.805 ± 0.012 | 0.846 ± 0.028 |
| six-head CNN, AdamW, UPGrad | Baco | 0.900 ± 0.039 | 0.894 ± 0.042 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.846 ± 0.026 | 0.872 ± 0.007 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.919 ± 0.014 | 0.873 ± 0.057 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.803 ± 0.020 | 0.833 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 232.4 | 4.8 | 5.8 | 5.0 |
| six-head CNN, AdamW, LS | Cab Franc | 4.6 | 219.0 | 9.0 | 17.4 |
| six-head CNN, AdamW, LS | Chardonnay | 8.2 | 0.0 | 232.6 | 9.2 |
| six-head CNN, AdamW, LS | Vidal | 12.2 | 33.0 | 10.2 | 194.6 |
| six-head CNN, AdamW, MGDA | Baco | 219.0 | 5.8 | 18.4 | 4.8 |
| six-head CNN, AdamW, MGDA | Cab Franc | 14.0 | 204.2 | 14.8 | 17.0 |
| six-head CNN, AdamW, MGDA | Chardonnay | 34.0 | 1.0 | 207.4 | 7.6 |
| six-head CNN, AdamW, MGDA | Vidal | 26.6 | 16.4 | 7.2 | 199.8 |
| six-head CNN, AdamW, MGDA-GN | Baco | 216.6 | 9.4 | 12.6 | 9.4 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 11.6 | 208.6 | 12.6 | 17.2 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 30.4 | 2.0 | 210.6 | 7.0 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 21.6 | 25.6 | 9.6 | 193.2 |
| six-head CNN, AdamW, MGDA-LN | Baco | 208.2 | 11.0 | 18.2 | 10.6 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 8.6 | 208.8 | 10.6 | 22.0 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 26.8 | 1.4 | 212.8 | 9.0 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 14.2 | 20.0 | 6.8 | 209.0 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 223.4 | 4.0 | 12.0 | 8.6 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 10.0 | 210.2 | 10.6 | 19.2 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 25.4 | 0.8 | 214.8 | 9.0 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 17.8 | 24.2 | 6.8 | 201.2 |
| six-head CNN, AdamW, UPGrad | Baco | 223.2 | 2.0 | 13.2 | 9.6 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 5.8 | 211.6 | 12.0 | 20.6 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 9.2 | 0.4 | 229.8 | 10.6 |
| six-head CNN, AdamW, UPGrad | Vidal | 11.6 | 28.6 | 9.0 | 200.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.668 ± 0.008 | 0.847 ± 0.035 | 0.607 ± 0.022 | 0.426 ± 0.005 | 0.567 ± 0.006 |
| six-head CNN, AdamW, MGDA | 0.675 ± 0.011 | 0.656 ± 0.024 | 0.681 ± 0.017 | 0.415 ± 0.012 | 0.509 ± 0.012 |
| six-head CNN, AdamW, MGDA-GN | 0.675 ± 0.010 | 0.767 ± 0.036 | 0.643 ± 0.012 | 0.426 ± 0.011 | 0.547 ± 0.017 |
| six-head CNN, AdamW, MGDA-LN | 0.680 ± 0.008 | 0.744 ± 0.039 | 0.658 ± 0.019 | 0.429 ± 0.007 | 0.544 ± 0.013 |
| six-head CNN, AdamW, MGDA-LGN | 0.681 ± 0.005 | 0.764 ± 0.018 | 0.653 ± 0.005 | 0.432 ± 0.005 | 0.552 ± 0.009 |
| six-head CNN, AdamW, UPGrad | 0.673 ± 0.007 | 0.823 ± 0.033 | 0.621 ± 0.014 | 0.428 ± 0.007 | 0.563 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 216.8 | 39.2 | 291.8 | 450.2 |
| six-head CNN, AdamW, MGDA | 168.0 | 88.0 | 236.6 | 505.4 |
| six-head CNN, AdamW, MGDA-GN | 196.4 | 59.6 | 265.0 | 477.0 |
| six-head CNN, AdamW, MGDA-LN | 190.4 | 65.6 | 253.8 | 488.2 |
| six-head CNN, AdamW, MGDA-LGN | 195.6 | 60.4 | 257.6 | 484.4 |
| six-head CNN, AdamW, UPGrad | 210.6 | 45.4 | 281.2 | 460.8 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.666 ± 0.013 | 0.598 ± 0.030 | 0.785 ± 0.033 | 0.831 ± 0.017 | 0.695 ± 0.018 |
| six-head CNN, AdamW, MGDA | 0.670 ± 0.021 | 0.635 ± 0.048 | 0.732 ± 0.035 | 0.807 ± 0.011 | 0.710 ± 0.028 |
| six-head CNN, AdamW, MGDA-GN | 0.681 ± 0.007 | 0.645 ± 0.013 | 0.744 ± 0.016 | 0.817 ± 0.008 | 0.721 ± 0.008 |
| six-head CNN, AdamW, MGDA-LN | 0.676 ± 0.005 | 0.645 ± 0.010 | 0.732 ± 0.016 | 0.809 ± 0.008 | 0.718 ± 0.005 |
| six-head CNN, AdamW, MGDA-LGN | 0.676 ± 0.016 | 0.620 ± 0.025 | 0.775 ± 0.016 | 0.829 ± 0.010 | 0.709 ± 0.018 |
| six-head CNN, AdamW, UPGrad | 0.679 ± 0.006 | 0.641 ± 0.017 | 0.746 ± 0.022 | 0.817 ± 0.010 | 0.718 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 381.0 | 256.0 | 77.6 | 283.4 |
| six-head CNN, AdamW, MGDA | 404.4 | 232.6 | 96.8 | 264.2 |
| six-head CNN, AdamW, MGDA-GN | 411.0 | 226.0 | 92.4 | 268.6 |
| six-head CNN, AdamW, MGDA-LN | 410.8 | 226.2 | 96.8 | 264.2 |
| six-head CNN, AdamW, MGDA-LGN | 394.8 | 242.2 | 81.4 | 279.6 |
| six-head CNN, AdamW, UPGrad | 408.2 | 228.8 | 91.8 | 269.2 |
