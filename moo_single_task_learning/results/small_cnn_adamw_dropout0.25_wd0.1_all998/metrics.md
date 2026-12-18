# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, AdamW, LS | 0.862 ± 0.025 |
| six-head CNN, AdamW, MGDA | 0.850 ± 0.024 |
| six-head CNN, AdamW, MGDA-GN | 0.772 ± 0.039 |
| six-head CNN, AdamW, MGDA-LN | 0.826 ± 0.029 |
| six-head CNN, AdamW, MGDA-LGN | 0.840 ± 0.029 |
| six-head CNN, AdamW, SVD-PGA | 0.714 ± 0.050 |
| six-head CNN, AdamW, OSNMF-PGA | 0.775 ± 0.050 |
| six-head CNN, AdamW, UPGrad | 0.860 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.883 ± 0.044 | 0.984 ± 0.024 |
| six-head CNN, AdamW, LS | Cab Franc | 0.827 ± 0.109 | 0.818 ± 0.097 |
| six-head CNN, AdamW, LS | Chardonnay | 0.903 ± 0.073 | 0.942 ± 0.040 |
| six-head CNN, AdamW, LS | Vidal | 0.834 ± 0.083 | 0.763 ± 0.093 |
| six-head CNN, AdamW, MGDA | Baco | 0.926 ± 0.014 | 0.926 ± 0.063 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.802 ± 0.034 | 0.794 ± 0.081 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.981 ± 0.021 | 0.912 ± 0.056 |
| six-head CNN, AdamW, MGDA | Vidal | 0.692 ± 0.092 | 0.770 ± 0.045 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.816 ± 0.111 | 0.862 ± 0.111 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.757 ± 0.165 | 0.772 ± 0.146 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.846 ± 0.071 | 0.837 ± 0.119 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.670 ± 0.133 | 0.723 ± 0.127 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.898 ± 0.054 | 0.878 ± 0.086 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.742 ± 0.092 | 0.821 ± 0.081 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.930 ± 0.071 | 0.924 ± 0.034 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.736 ± 0.115 | 0.707 ± 0.058 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.911 ± 0.028 | 0.834 ± 0.126 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.768 ± 0.076 | 0.891 ± 0.063 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.978 ± 0.011 | 0.874 ± 0.071 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.705 ± 0.071 | 0.802 ± 0.091 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.804 ± 0.174 | 0.787 ± 0.118 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.802 ± 0.069 | 0.696 ± 0.111 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.831 ± 0.152 | 0.666 ± 0.077 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.418 ± 0.118 | 0.835 ± 0.082 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.882 ± 0.064 | 0.784 ± 0.149 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.690 ± 0.115 | 0.910 ± 0.032 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.875 ± 0.095 | 0.751 ± 0.074 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.652 ± 0.110 | 0.742 ± 0.152 |
| six-head CNN, AdamW, UPGrad | Baco | 0.896 ± 0.098 | 0.919 ± 0.090 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.813 ± 0.058 | 0.843 ± 0.130 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.948 ± 0.041 | 0.926 ± 0.020 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.785 ± 0.025 | 0.793 ± 0.092 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 219.0 | 4.2 | 10.6 | 14.2 |
| six-head CNN, AdamW, LS | Cab Franc | 0.2 | 206.8 | 1.4 | 41.6 |
| six-head CNN, AdamW, LS | Chardonnay | 0.6 | 10.2 | 225.8 | 13.4 |
| six-head CNN, AdamW, LS | Vidal | 3.0 | 37.0 | 1.6 | 208.4 |
| six-head CNN, AdamW, MGDA | Baco | 229.6 | 0.2 | 7.8 | 10.4 |
| six-head CNN, AdamW, MGDA | Cab Franc | 4.4 | 200.6 | 5.4 | 39.6 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.6 | 2.4 | 245.2 | 1.8 |
| six-head CNN, AdamW, MGDA | Vidal | 14.4 | 51.4 | 11.2 | 173.0 |
| six-head CNN, AdamW, MGDA-GN | Baco | 202.4 | 6.0 | 21.6 | 18.0 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 9.2 | 189.2 | 9.6 | 42.0 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 2.0 | 19.2 | 211.4 | 17.4 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 26.8 | 42.6 | 13.0 | 167.6 |
| six-head CNN, AdamW, MGDA-LN | Baco | 222.8 | 3.4 | 9.2 | 12.6 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 7.0 | 185.4 | 4.8 | 52.8 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 3.2 | 1.6 | 232.6 | 12.6 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 22.4 | 38.0 | 5.6 | 184.0 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 226.0 | 1.0 | 8.0 | 13.0 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 12.2 | 192.0 | 15.2 | 30.6 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 1.4 | 1.2 | 244.4 | 3.0 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 36.8 | 23.2 | 13.8 | 176.2 |
| six-head CNN, AdamW, SVD-PGA | Baco | 199.4 | 10.6 | 35.0 | 3.0 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 9.8 | 200.4 | 25.8 | 14.0 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 10.6 | 28.6 | 207.8 | 3.0 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 41.4 | 56.0 | 48.0 | 104.6 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 218.8 | 1.4 | 23.4 | 4.4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 16.0 | 172.4 | 13.6 | 48.0 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 17.8 | 3.8 | 218.8 | 9.6 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 35.8 | 12.6 | 38.6 | 163.0 |
| six-head CNN, AdamW, UPGrad | Baco | 222.2 | 8.8 | 11.4 | 5.6 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 5.0 | 203.2 | 2.6 | 39.2 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.4 | 3.0 | 237.0 | 9.6 |
| six-head CNN, AdamW, UPGrad | Vidal | 17.2 | 31.6 | 5.0 | 196.2 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.699 ± 0.004 | 0.809 ± 0.034 | 0.662 ± 0.015 | 0.452 ± 0.003 | 0.580 ± 0.009 |
| six-head CNN, AdamW, MGDA | 0.691 ± 0.014 | 0.751 ± 0.083 | 0.670 ± 0.036 | 0.440 ± 0.015 | 0.554 ± 0.029 |
| six-head CNN, AdamW, MGDA-GN | 0.662 ± 0.024 | 0.771 ± 0.076 | 0.624 ± 0.056 | 0.416 ± 0.016 | 0.539 ± 0.017 |
| six-head CNN, AdamW, MGDA-LN | 0.678 ± 0.019 | 0.805 ± 0.078 | 0.635 ± 0.046 | 0.432 ± 0.015 | 0.561 ± 0.022 |
| six-head CNN, AdamW, MGDA-LGN | 0.645 ± 0.048 | 0.863 ± 0.025 | 0.570 ± 0.066 | 0.412 ± 0.036 | 0.557 ± 0.034 |
| six-head CNN, AdamW, SVD-PGA | 0.633 ± 0.062 | 0.740 ± 0.112 | 0.596 ± 0.112 | 0.393 ± 0.044 | 0.509 ± 0.036 |
| six-head CNN, AdamW, OSNMF-PGA | 0.636 ± 0.042 | 0.777 ± 0.103 | 0.587 ± 0.074 | 0.395 ± 0.033 | 0.522 ± 0.041 |
| six-head CNN, AdamW, UPGrad | 0.681 ± 0.020 | 0.837 ± 0.054 | 0.628 ± 0.039 | 0.437 ± 0.016 | 0.574 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 207.0 | 49.0 | 251.0 | 491.0 |
| six-head CNN, AdamW, MGDA | 192.2 | 63.8 | 244.6 | 497.4 |
| six-head CNN, AdamW, MGDA-GN | 197.4 | 58.6 | 279.0 | 463.0 |
| six-head CNN, AdamW, MGDA-LN | 206.0 | 50.0 | 271.2 | 470.8 |
| six-head CNN, AdamW, MGDA-LGN | 221.0 | 35.0 | 318.8 | 423.2 |
| six-head CNN, AdamW, SVD-PGA | 189.4 | 66.6 | 299.4 | 442.6 |
| six-head CNN, AdamW, OSNMF-PGA | 198.8 | 57.2 | 306.2 | 435.8 |
| six-head CNN, AdamW, UPGrad | 214.2 | 41.8 | 276.2 | 465.8 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.687 ± 0.009 | 0.668 ± 0.033 | 0.721 ± 0.037 | 0.809 ± 0.012 | 0.731 ± 0.015 |
| six-head CNN, AdamW, MGDA | 0.677 ± 0.024 | 0.681 ± 0.047 | 0.671 ± 0.054 | 0.786 ± 0.023 | 0.729 ± 0.026 |
| six-head CNN, AdamW, MGDA-GN | 0.641 ± 0.042 | 0.622 ± 0.110 | 0.675 ± 0.085 | 0.774 ± 0.022 | 0.684 ± 0.063 |
| six-head CNN, AdamW, MGDA-LN | 0.651 ± 0.034 | 0.595 ± 0.079 | 0.749 ± 0.051 | 0.808 ± 0.014 | 0.682 ± 0.048 |
| six-head CNN, AdamW, MGDA-LGN | 0.642 ± 0.035 | 0.560 ± 0.068 | 0.786 ± 0.028 | 0.822 ± 0.012 | 0.665 ± 0.049 |
| six-head CNN, AdamW, SVD-PGA | 0.610 ± 0.030 | 0.544 ± 0.087 | 0.725 ± 0.120 | 0.785 ± 0.051 | 0.637 ± 0.055 |
| six-head CNN, AdamW, OSNMF-PGA | 0.642 ± 0.048 | 0.571 ± 0.108 | 0.768 ± 0.068 | 0.816 ± 0.024 | 0.666 ± 0.076 |
| six-head CNN, AdamW, UPGrad | 0.660 ± 0.036 | 0.597 ± 0.084 | 0.772 ± 0.056 | 0.824 ± 0.022 | 0.689 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 425.4 | 211.6 | 100.6 | 260.4 |
| six-head CNN, AdamW, MGDA | 433.6 | 203.4 | 118.8 | 242.2 |
| six-head CNN, AdamW, MGDA-GN | 396.0 | 241.0 | 117.4 | 243.6 |
| six-head CNN, AdamW, MGDA-LN | 378.8 | 258.2 | 90.6 | 270.4 |
| six-head CNN, AdamW, MGDA-LGN | 357.0 | 280.0 | 77.4 | 283.6 |
| six-head CNN, AdamW, SVD-PGA | 346.6 | 290.4 | 99.2 | 261.8 |
| six-head CNN, AdamW, OSNMF-PGA | 363.8 | 273.2 | 83.8 | 277.2 |
| six-head CNN, AdamW, UPGrad | 380.0 | 257.0 | 82.2 | 278.8 |
