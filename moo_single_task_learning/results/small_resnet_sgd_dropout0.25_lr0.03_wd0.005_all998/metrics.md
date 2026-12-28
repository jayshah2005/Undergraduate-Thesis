# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.847 ± 0.027 |
| six-head small ResNet, SGD, UPGrad | 0.882 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.910 ± 0.053 | 0.890 ± 0.076 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.754 ± 0.081 | 0.880 ± 0.049 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.970 ± 0.010 | 0.883 ± 0.038 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.757 ± 0.045 | 0.753 ± 0.060 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.941 ± 0.035 | 0.933 ± 0.051 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.854 ± 0.051 | 0.863 ± 0.026 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.945 ± 0.044 | 0.940 ± 0.031 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 ± 0.016 | 0.799 ± 0.050 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | Baco | 225.6 | 0.0 | 4.8 | 17.6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 1.6 | 188.4 | 19.0 | 41.0 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1.0 | 1.6 | 242.4 | 5.0 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 27.2 | 24.8 | 8.8 | 189.2 |
| six-head small ResNet, SGD, UPGrad | Baco | 233.4 | 0.0 | 5.4 | 9.2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1.8 | 213.6 | 2.8 | 31.8 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.2 | 4.2 | 236.2 | 9.4 |
| six-head small ResNet, SGD, UPGrad | Vidal | 15.6 | 30.2 | 7.2 | 197.0 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.676 ± 0.013 | 0.720 ± 0.126 | 0.660 ± 0.044 | 0.421 ± 0.019 | 0.529 ± 0.047 |
| six-head small ResNet, SGD, UPGrad | 0.678 ± 0.019 | 0.720 ± 0.078 | 0.664 ± 0.043 | 0.425 ± 0.018 | 0.533 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 184.2 | 71.8 | 252.0 | 490.0 |
| six-head small ResNet, SGD, UPGrad | 184.2 | 71.8 | 249.4 | 492.6 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.644 ± 0.029 | 0.615 ± 0.064 | 0.695 ± 0.076 | 0.783 ± 0.033 | 0.687 ± 0.037 |
| six-head small ResNet, SGD, UPGrad | 0.674 ± 0.013 | 0.639 ± 0.033 | 0.735 ± 0.027 | 0.810 ± 0.009 | 0.714 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 391.8 | 245.2 | 110.2 | 250.8 |
| six-head small ResNet, SGD, UPGrad | 407.0 | 230.0 | 95.8 | 265.2 |
