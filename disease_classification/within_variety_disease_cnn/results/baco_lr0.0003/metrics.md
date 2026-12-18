# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.531 ± 0.078 | 0.583 ± 0.078 | 0.492 ± 0.123 | 0.471 ± 0.072 | 0.519 ± 0.063 |
| CNN, mean pool | 0.527 ± 0.061 | 0.572 ± 0.153 | 0.492 ± 0.215 | 0.472 ± 0.045 | 0.505 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62.4 | 44.6 | 71.6 | 69.4 |
| CNN, mean pool | 61.2 | 45.8 | 71.6 | 69.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.485 ± 0.047 | 0.418 ± 0.168 | 0.565 ± 0.121 | 0.524 ± 0.045 | 0.454 ± 0.127 |
| CNN, mean pool | 0.502 ± 0.025 | 0.468 ± 0.159 | 0.543 ± 0.167 | 0.552 ± 0.033 | 0.494 ± 0.097 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56.4 | 78.6 | 49.2 | 63.8 |
| CNN, mean pool | 63.2 | 71.8 | 51.6 | 61.4 |
