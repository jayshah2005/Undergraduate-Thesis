# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 ± 0.069 | 0.462 ± 0.125 | 0.529 ± 0.101 | 0.423 ± 0.080 | 0.439 ± 0.101 |
| CNN + CBAM, mean pool | 0.535 ± 0.056 | 0.413 ± 0.213 | 0.627 ± 0.165 | 0.452 ± 0.082 | 0.410 ± 0.153 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49.4 | 57.6 | 66.4 | 74.6 |
| CNN + CBAM, mean pool | 44.2 | 62.8 | 52.6 | 88.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.498 ± 0.012 | 0.421 ± 0.146 | 0.591 ± 0.156 | 0.554 ± 0.010 | 0.465 ± 0.099 |
| CNN + CBAM, mean pool | 0.519 ± 0.019 | 0.441 ± 0.107 | 0.612 ± 0.112 | 0.579 ± 0.023 | 0.494 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 56.8 | 78.2 | 46.2 | 66.8 |
| CNN + CBAM, mean pool | 59.6 | 75.4 | 43.8 | 69.2 |
