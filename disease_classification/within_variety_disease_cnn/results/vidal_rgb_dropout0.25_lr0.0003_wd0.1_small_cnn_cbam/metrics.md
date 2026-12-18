# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.482 ± 0.117 | 0.454 ± 0.175 | 0.485 ± 0.148 | 0.090 ± 0.022 | 0.149 ± 0.041 |
| CNN + CBAM, mean pool | 0.502 ± 0.105 | 0.385 ± 0.139 | 0.516 ± 0.128 | 0.084 ± 0.019 | 0.137 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.8 | 14.2 | 115.4 | 108.6 |
| CNN + CBAM, mean pool | 10.0 | 16.0 | 108.4 | 115.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.463 ± 0.038 | 0.355 ± 0.089 | 0.706 ± 0.105 | 0.736 ± 0.041 | 0.472 ± 0.079 |
| CNN + CBAM, mean pool | 0.464 ± 0.036 | 0.376 ± 0.057 | 0.662 ± 0.054 | 0.714 ± 0.032 | 0.491 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61.4 | 111.6 | 22.6 | 54.4 |
| CNN + CBAM, mean pool | 65.0 | 108.0 | 26.0 | 51.0 |
