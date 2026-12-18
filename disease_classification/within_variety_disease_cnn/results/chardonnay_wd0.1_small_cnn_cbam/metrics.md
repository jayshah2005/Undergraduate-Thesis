# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.555 ± 0.018 | 0.439 ± 0.082 | 0.666 ± 0.084 | 0.559 ± 0.030 | 0.487 ± 0.052 |
| CNN + CBAM, mean pool | 0.546 ± 0.018 | 0.502 ± 0.071 | 0.589 ± 0.088 | 0.540 ± 0.023 | 0.517 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.6 | 68.4 | 42.8 | 85.2 |
| CNN + CBAM, mean pool | 61.2 | 60.8 | 52.6 | 75.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.558 ± 0.043 | 0.493 ± 0.087 | 0.593 ± 0.098 | 0.399 ± 0.033 | 0.438 ± 0.038 |
| CNN + CBAM, mean pool | 0.583 ± 0.042 | 0.516 ± 0.064 | 0.620 ± 0.088 | 0.429 ± 0.042 | 0.465 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 43.4 | 44.6 | 66.0 | 96.0 |
| CNN + CBAM, mean pool | 45.4 | 42.6 | 61.6 | 100.4 |
