# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.482 ± 0.061 | 0.477 ± 0.187 | 0.487 ± 0.187 | 0.410 ± 0.049 | 0.426 ± 0.121 |
| CNN + CBAM, mean pool | 0.494 ± 0.060 | 0.523 ± 0.292 | 0.471 ± 0.249 | 0.418 ± 0.109 | 0.439 ± 0.168 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 51.0 | 56.0 | 72.4 | 68.6 |
| CNN + CBAM, mean pool | 56.0 | 51.0 | 74.6 | 66.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.497 ± 0.021 | 0.393 ± 0.079 | 0.621 ± 0.067 | 0.552 ± 0.025 | 0.456 ± 0.056 |
| CNN + CBAM, mean pool | 0.502 ± 0.020 | 0.447 ± 0.151 | 0.568 ± 0.157 | 0.556 ± 0.027 | 0.483 ± 0.098 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.0 | 82.0 | 42.8 | 70.2 |
| CNN + CBAM, mean pool | 60.4 | 74.6 | 48.8 | 64.2 |
