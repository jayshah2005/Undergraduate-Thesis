# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.556 ± 0.067 | 0.568 ± 0.123 | 0.548 ± 0.092 | 0.488 ± 0.066 | 0.522 ± 0.082 |
| CNN + CBAM, mean pool | 0.564 ± 0.022 | 0.570 ± 0.168 | 0.559 ± 0.114 | 0.492 ± 0.028 | 0.521 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60.8 | 46.2 | 63.8 | 77.2 |
| CNN + CBAM, mean pool | 61.0 | 46.0 | 62.2 | 78.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.516 ± 0.006 | 0.526 ± 0.131 | 0.504 ± 0.150 | 0.562 ± 0.017 | 0.536 ± 0.059 |
| CNN + CBAM, mean pool | 0.514 ± 0.045 | 0.480 ± 0.131 | 0.554 ± 0.133 | 0.566 ± 0.047 | 0.510 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71.0 | 64.0 | 56.0 | 57.0 |
| CNN + CBAM, mean pool | 64.8 | 70.2 | 50.4 | 62.6 |
