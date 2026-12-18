# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.514 ± 0.190 | 0.438 ± 0.160 | 0.523 ± 0.228 | 0.102 ± 0.027 | 0.161 ± 0.033 |
| CNN + CBAM, mean pool | 0.594 ± 0.147 | 0.300 ± 0.162 | 0.628 ± 0.179 | 0.081 ± 0.027 | 0.123 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.4 | 14.6 | 106.8 | 117.2 |
| CNN + CBAM, mean pool | 7.8 | 18.2 | 83.4 | 140.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.464 ± 0.016 | 0.366 ± 0.023 | 0.683 ± 0.068 | 0.724 ± 0.037 | 0.486 ± 0.018 |
| CNN + CBAM, mean pool | 0.501 ± 0.038 | 0.438 ± 0.068 | 0.642 ± 0.073 | 0.733 ± 0.034 | 0.546 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.4 | 109.6 | 24.4 | 52.6 |
| CNN + CBAM, mean pool | 75.8 | 97.2 | 27.6 | 49.4 |
