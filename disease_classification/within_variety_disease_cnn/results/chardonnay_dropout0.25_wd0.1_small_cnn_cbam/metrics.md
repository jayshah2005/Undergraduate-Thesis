# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.554 ± 0.035 | 0.510 ± 0.074 | 0.595 ± 0.077 | 0.547 ± 0.038 | 0.526 ± 0.044 |
| CNN + CBAM, mean pool | 0.553 ± 0.012 | 0.528 ± 0.047 | 0.577 ± 0.068 | 0.545 ± 0.019 | 0.535 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 62.2 | 59.8 | 51.8 | 76.2 |
| CNN + CBAM, mean pool | 64.4 | 57.6 | 54.2 | 73.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.568 ± 0.053 | 0.536 ± 0.101 | 0.585 ± 0.095 | 0.415 ± 0.049 | 0.465 ± 0.056 |
| CNN + CBAM, mean pool | 0.554 ± 0.087 | 0.500 ± 0.088 | 0.583 ± 0.179 | 0.411 ± 0.064 | 0.441 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.2 | 40.8 | 67.2 | 94.8 |
| CNN + CBAM, mean pool | 44.0 | 44.0 | 67.6 | 94.4 |
