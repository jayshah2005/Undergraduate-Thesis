# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.542 ± 0.070 | 0.520 ± 0.158 | 0.559 ± 0.135 | 0.474 ± 0.072 | 0.487 ± 0.097 |
| CNN + CBAM, mean pool | 0.582 ± 0.022 | 0.557 ± 0.148 | 0.601 ± 0.100 | 0.514 ± 0.025 | 0.527 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55.6 | 51.4 | 62.2 | 78.8 |
| CNN + CBAM, mean pool | 59.6 | 47.4 | 56.2 | 84.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.505 ± 0.018 | 0.542 ± 0.082 | 0.460 ± 0.067 | 0.545 ± 0.013 | 0.541 ± 0.047 |
| CNN + CBAM, mean pool | 0.502 ± 0.034 | 0.564 ± 0.151 | 0.428 ± 0.110 | 0.536 ± 0.029 | 0.543 ± 0.097 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 73.2 | 61.8 | 61.0 | 52.0 |
| CNN + CBAM, mean pool | 76.2 | 58.8 | 64.6 | 48.4 |
