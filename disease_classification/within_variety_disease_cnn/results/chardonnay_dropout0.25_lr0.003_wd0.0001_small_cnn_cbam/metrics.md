# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.557 ± 0.011 | 0.528 ± 0.047 | 0.584 ± 0.063 | 0.549 ± 0.017 | 0.537 ± 0.018 |
| CNN + CBAM, mean pool | 0.560 ± 0.041 | 0.570 ± 0.126 | 0.550 ± 0.126 | 0.549 ± 0.042 | 0.553 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.4 | 57.6 | 53.2 | 74.8 |
| CNN + CBAM, mean pool | 69.6 | 52.4 | 57.6 | 70.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.579 ± 0.059 | 0.439 ± 0.072 | 0.656 ± 0.121 | 0.421 ± 0.066 | 0.423 ± 0.029 |
| CNN + CBAM, mean pool | 0.586 ± 0.058 | 0.439 ± 0.090 | 0.665 ± 0.108 | 0.424 ± 0.071 | 0.425 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.6 | 49.4 | 55.8 | 106.2 |
| CNN + CBAM, mean pool | 38.6 | 49.4 | 54.2 | 107.8 |
