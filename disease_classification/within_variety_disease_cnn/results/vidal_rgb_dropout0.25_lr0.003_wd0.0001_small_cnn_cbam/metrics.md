# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.446 ± 0.128 | 0.377 ± 0.129 | 0.454 ± 0.157 | 0.073 ± 0.009 | 0.121 ± 0.021 |
| CNN + CBAM, mean pool | 0.486 ± 0.147 | 0.446 ± 0.153 | 0.490 ± 0.179 | 0.093 ± 0.012 | 0.150 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.8 | 16.2 | 122.2 | 101.8 |
| CNN + CBAM, mean pool | 11.6 | 14.4 | 114.2 | 109.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.498 ± 0.041 | 0.459 ± 0.046 | 0.587 ± 0.048 | 0.713 ± 0.036 | 0.558 ± 0.044 |
| CNN + CBAM, mean pool | 0.486 ± 0.018 | 0.428 ± 0.030 | 0.618 ± 0.034 | 0.716 ± 0.017 | 0.535 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 79.4 | 93.6 | 31.8 | 45.2 |
| CNN + CBAM, mean pool | 74.0 | 99.0 | 29.4 | 47.6 |
