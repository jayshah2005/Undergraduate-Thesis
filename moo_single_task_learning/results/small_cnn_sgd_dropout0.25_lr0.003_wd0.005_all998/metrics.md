# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| six-head CNN, SGD, LS | 0.889 ± 0.011 |
| six-head CNN, SGD, MGDA | 0.872 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.959 ± 0.037 | 0.957 ± 0.023 |
| six-head CNN, SGD, LS | Cab Franc | 0.830 ± 0.029 | 0.839 ± 0.013 |
| six-head CNN, SGD, LS | Chardonnay | 0.970 ± 0.019 | 0.982 ± 0.013 |
| six-head CNN, SGD, LS | Vidal | 0.798 ± 0.012 | 0.783 ± 0.025 |
| six-head CNN, SGD, MGDA | Baco | 0.976 ± 0.024 | 0.960 ± 0.025 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.790 ± 0.051 | 0.804 ± 0.060 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.942 ± 0.045 | 0.944 ± 0.018 |
| six-head CNN, SGD, MGDA | Vidal | 0.779 ± 0.054 | 0.785 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237.8 | 0.0 | 1.4 | 8.8 |
| six-head CNN, SGD, LS | Cab Franc | 0.2 | 207.6 | 2.0 | 40.2 |
| six-head CNN, SGD, LS | Chardonnay | 0.0 | 1.2 | 242.4 | 6.4 |
| six-head CNN, SGD, LS | Vidal | 10.6 | 38.8 | 1.2 | 199.4 |
| six-head CNN, SGD, MGDA | Baco | 242.0 | 0.0 | 4.6 | 1.4 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.0 | 197.4 | 6.6 | 46.0 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.2 | 7.6 | 235.6 | 6.6 |
| six-head CNN, SGD, MGDA | Vidal | 10.0 | 42.2 | 3.0 | 194.8 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.695 ± 0.010 | 0.862 ± 0.026 | 0.637 ± 0.019 | 0.451 ± 0.008 | 0.592 ± 0.009 |
| six-head CNN, SGD, MGDA | 0.701 ± 0.010 | 0.732 ± 0.061 | 0.690 ± 0.019 | 0.449 ± 0.014 | 0.556 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 220.6 | 35.4 | 269.0 | 473.0 |
| six-head CNN, SGD, MGDA | 187.4 | 68.6 | 230.0 | 512.0 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.674 ± 0.011 | 0.625 ± 0.023 | 0.761 ± 0.018 | 0.822 ± 0.008 | 0.710 ± 0.014 |
| six-head CNN, SGD, MGDA | 0.684 ± 0.003 | 0.664 ± 0.029 | 0.719 ± 0.047 | 0.808 ± 0.019 | 0.728 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 398.4 | 238.6 | 86.4 | 274.6 |
| six-head CNN, SGD, MGDA | 422.8 | 214.2 | 101.4 | 259.6 |
