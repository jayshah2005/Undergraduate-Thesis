# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, AdamW, LS | 0.888 ± 0.014 |
| six-head CNN, AdamW, MGDA | 0.869 ± 0.012 |
| six-head CNN, AdamW, MGDA-GN | 0.861 ± 0.035 |
| six-head CNN, AdamW, MGDA-LN | 0.832 ± 0.038 |
| six-head CNN, AdamW, MGDA-LGN | 0.871 ± 0.023 |
| six-head CNN, AdamW, SVD-PGA | 0.838 ± 0.017 |
| six-head CNN, AdamW, OSNMF-PGA | 0.871 ± 0.031 |
| six-head CNN, AdamW, UPGrad | 0.894 ± 0.008 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.934 ± 0.031 | 0.964 ± 0.044 |
| six-head CNN, AdamW, LS | Cab Franc | 0.844 ± 0.063 | 0.833 ± 0.041 |
| six-head CNN, AdamW, LS | Chardonnay | 0.990 ± 0.009 | 0.942 ± 0.032 |
| six-head CNN, AdamW, LS | Vidal | 0.783 ± 0.018 | 0.818 ± 0.047 |
| six-head CNN, AdamW, MGDA | Baco | 0.896 ± 0.042 | 0.884 ± 0.050 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.811 ± 0.039 | 0.865 ± 0.031 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.986 ± 0.011 | 0.914 ± 0.041 |
| six-head CNN, AdamW, MGDA | Vidal | 0.784 ± 0.026 | 0.823 ± 0.085 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.902 ± 0.062 | 0.931 ± 0.066 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.797 ± 0.094 | 0.810 ± 0.014 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.977 ± 0.021 | 0.913 ± 0.039 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.768 ± 0.038 | 0.813 ± 0.133 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.881 ± 0.064 | 0.977 ± 0.023 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.782 ± 0.048 | 0.754 ± 0.057 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.967 ± 0.023 | 0.861 ± 0.091 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.698 ± 0.082 | 0.764 ± 0.098 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.902 ± 0.041 | 0.942 ± 0.044 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.825 ± 0.049 | 0.828 ± 0.042 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.982 ± 0.007 | 0.887 ± 0.073 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.775 ± 0.058 | 0.844 ± 0.075 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.878 ± 0.060 | 0.926 ± 0.072 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.760 ± 0.035 | 0.813 ± 0.045 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.938 ± 0.052 | 0.912 ± 0.043 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.777 ± 0.040 | 0.725 ± 0.056 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.900 ± 0.066 | 0.963 ± 0.027 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.793 ± 0.049 | 0.837 ± 0.060 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.983 ± 0.013 | 0.897 ± 0.048 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.806 ± 0.081 | 0.798 ± 0.074 |
| six-head CNN, AdamW, UPGrad | Baco | 0.956 ± 0.031 | 0.927 ± 0.056 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.874 ± 0.031 | 0.833 ± 0.059 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.972 ± 0.026 | 0.965 ± 0.020 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.775 ± 0.031 | 0.860 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 231.6 | 0.0 | 9.6 | 6.8 |
| six-head CNN, AdamW, LS | Cab Franc | 1.4 | 211.0 | 2.6 | 35.0 |
| six-head CNN, AdamW, LS | Chardonnay | 0.0 | 0.2 | 247.6 | 2.2 |
| six-head CNN, AdamW, LS | Vidal | 8.0 | 42.8 | 3.4 | 195.8 |
| six-head CNN, AdamW, MGDA | Baco | 222.2 | 2.4 | 11.4 | 12.0 |
| six-head CNN, AdamW, MGDA | Cab Franc | 6.6 | 202.8 | 9.6 | 31.0 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.2 | 1.6 | 246.4 | 1.8 |
| six-head CNN, AdamW, MGDA | Vidal | 23.4 | 27.8 | 2.8 | 196.0 |
| six-head CNN, AdamW, MGDA-GN | Baco | 223.8 | 1.2 | 9.8 | 13.2 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 9.4 | 199.2 | 8.4 | 33.0 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.6 | 1.4 | 244.2 | 3.8 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 8.4 | 44.0 | 5.6 | 192.0 |
| six-head CNN, AdamW, MGDA-LN | Baco | 218.4 | 1.0 | 16.2 | 12.4 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 1.2 | 195.4 | 14.6 | 38.8 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.6 | 2.4 | 241.8 | 5.2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 3.6 | 61.6 | 10.4 | 174.4 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 223.6 | 2.8 | 11.4 | 10.2 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 3.2 | 206.2 | 14.2 | 26.4 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.4 | 2.4 | 245.6 | 1.6 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 10.4 | 38.4 | 7.4 | 193.8 |
| six-head CNN, AdamW, SVD-PGA | Baco | 217.8 | 2.2 | 8.4 | 19.6 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 5.0 | 190.0 | 10.0 | 45.0 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1.0 | 4.0 | 234.6 | 10.4 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 12.8 | 38.0 | 5.0 | 194.2 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 223.2 | 2.0 | 11.8 | 11.0 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 3.0 | 198.2 | 10.6 | 38.2 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.0 | 1.0 | 245.8 | 3.2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 5.6 | 36.4 | 6.4 | 201.6 |
| six-head CNN, AdamW, UPGrad | Baco | 237.2 | 0.6 | 5.0 | 5.2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 7.2 | 218.6 | 2.2 | 22.0 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.6 | 2.0 | 243.0 | 4.4 |
| six-head CNN, AdamW, UPGrad | Vidal | 11.8 | 42.8 | 1.6 | 193.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.695 ± 0.011 | 0.883 ± 0.016 | 0.630 ± 0.017 | 0.451 ± 0.009 | 0.597 ± 0.008 |
| six-head CNN, AdamW, MGDA | 0.687 ± 0.015 | 0.827 ± 0.038 | 0.639 ± 0.023 | 0.441 ± 0.014 | 0.575 ± 0.017 |
| six-head CNN, AdamW, MGDA-GN | 0.681 ± 0.013 | 0.832 ± 0.029 | 0.629 ± 0.023 | 0.437 ± 0.011 | 0.572 ± 0.011 |
| six-head CNN, AdamW, MGDA-LN | 0.684 ± 0.018 | 0.823 ± 0.025 | 0.635 ± 0.029 | 0.438 ± 0.016 | 0.572 ± 0.012 |
| six-head CNN, AdamW, MGDA-LGN | 0.689 ± 0.014 | 0.823 ± 0.028 | 0.643 ± 0.024 | 0.443 ± 0.013 | 0.576 ± 0.011 |
| six-head CNN, AdamW, SVD-PGA | 0.685 ± 0.016 | 0.788 ± 0.076 | 0.650 ± 0.039 | 0.437 ± 0.015 | 0.562 ± 0.025 |
| six-head CNN, AdamW, OSNMF-PGA | 0.700 ± 0.009 | 0.846 ± 0.017 | 0.650 ± 0.013 | 0.455 ± 0.009 | 0.591 ± 0.009 |
| six-head CNN, AdamW, UPGrad | 0.685 ± 0.020 | 0.874 ± 0.021 | 0.619 ± 0.026 | 0.442 ± 0.018 | 0.587 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 226.0 | 30.0 | 274.8 | 467.2 |
| six-head CNN, AdamW, MGDA | 211.6 | 44.4 | 268.2 | 473.8 |
| six-head CNN, AdamW, MGDA-GN | 213.0 | 43.0 | 275.2 | 466.8 |
| six-head CNN, AdamW, MGDA-LN | 210.8 | 45.2 | 270.6 | 471.4 |
| six-head CNN, AdamW, MGDA-LGN | 210.6 | 45.4 | 264.8 | 477.2 |
| six-head CNN, AdamW, SVD-PGA | 201.8 | 54.2 | 259.8 | 482.2 |
| six-head CNN, AdamW, OSNMF-PGA | 216.6 | 39.4 | 259.8 | 482.2 |
| six-head CNN, AdamW, UPGrad | 223.8 | 32.2 | 282.6 | 459.4 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.656 ± 0.022 | 0.575 ± 0.037 | 0.799 ± 0.019 | 0.835 ± 0.013 | 0.680 ± 0.028 |
| six-head CNN, AdamW, MGDA | 0.660 ± 0.025 | 0.620 ± 0.055 | 0.731 ± 0.031 | 0.803 ± 0.008 | 0.698 ± 0.036 |
| six-head CNN, AdamW, MGDA-GN | 0.657 ± 0.017 | 0.603 ± 0.047 | 0.752 ± 0.048 | 0.812 ± 0.020 | 0.690 ± 0.028 |
| six-head CNN, AdamW, MGDA-LN | 0.657 ± 0.009 | 0.596 ± 0.027 | 0.765 ± 0.038 | 0.818 ± 0.019 | 0.689 ± 0.014 |
| six-head CNN, AdamW, MGDA-LGN | 0.659 ± 0.009 | 0.602 ± 0.021 | 0.760 ± 0.038 | 0.816 ± 0.020 | 0.692 ± 0.011 |
| six-head CNN, AdamW, SVD-PGA | 0.658 ± 0.023 | 0.619 ± 0.051 | 0.726 ± 0.032 | 0.800 ± 0.010 | 0.697 ± 0.031 |
| six-head CNN, AdamW, OSNMF-PGA | 0.658 ± 0.024 | 0.623 ± 0.038 | 0.720 ± 0.038 | 0.797 ± 0.021 | 0.699 ± 0.027 |
| six-head CNN, AdamW, UPGrad | 0.665 ± 0.015 | 0.602 ± 0.040 | 0.775 ± 0.029 | 0.826 ± 0.010 | 0.695 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 366.2 | 270.8 | 72.6 | 288.4 |
| six-head CNN, AdamW, MGDA | 395.0 | 242.0 | 97.2 | 263.8 |
| six-head CNN, AdamW, MGDA-GN | 383.8 | 253.2 | 89.6 | 271.4 |
| six-head CNN, AdamW, MGDA-LN | 379.8 | 257.2 | 85.0 | 276.0 |
| six-head CNN, AdamW, MGDA-LGN | 383.2 | 253.8 | 86.8 | 274.2 |
| six-head CNN, AdamW, SVD-PGA | 394.0 | 243.0 | 98.8 | 262.2 |
| six-head CNN, AdamW, OSNMF-PGA | 396.8 | 240.2 | 101.2 | 259.8 |
| six-head CNN, AdamW, UPGrad | 383.4 | 253.6 | 81.2 | 279.8 |
