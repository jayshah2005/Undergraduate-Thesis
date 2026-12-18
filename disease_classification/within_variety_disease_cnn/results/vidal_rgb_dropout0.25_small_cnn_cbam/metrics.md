# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.583 ± 0.123 | 0.362 ± 0.160 | 0.609 ± 0.152 | 0.097 ± 0.022 | 0.149 ± 0.037 |
| CNN + CBAM, mean pool | 0.535 ± 0.196 | 0.415 ± 0.142 | 0.549 ± 0.235 | 0.117 ± 0.056 | 0.164 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.4 | 16.6 | 87.6 | 136.4 |
| CNN + CBAM, mean pool | 10.8 | 15.2 | 101.0 | 123.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.470 ± 0.038 | 0.386 ± 0.059 | 0.657 ± 0.041 | 0.715 ± 0.029 | 0.500 ± 0.054 |
| CNN + CBAM, mean pool | 0.490 ± 0.032 | 0.421 ± 0.036 | 0.644 ± 0.042 | 0.726 ± 0.033 | 0.532 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66.8 | 106.2 | 26.4 | 50.6 |
| CNN + CBAM, mean pool | 72.8 | 100.2 | 27.4 | 49.6 |
