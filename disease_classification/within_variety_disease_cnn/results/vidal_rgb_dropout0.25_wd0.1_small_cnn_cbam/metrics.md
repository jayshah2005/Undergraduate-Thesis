# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.572 ± 0.106 | 0.338 ± 0.183 | 0.599 ± 0.135 | 0.086 ± 0.028 | 0.135 ± 0.048 |
| CNN + CBAM, mean pool | 0.543 ± 0.204 | 0.400 ± 0.182 | 0.560 ± 0.246 | 0.119 ± 0.069 | 0.160 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8.8 | 17.2 | 89.8 | 134.2 |
| CNN + CBAM, mean pool | 10.4 | 15.6 | 98.6 | 125.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.456 ± 0.009 | 0.362 ± 0.038 | 0.668 ± 0.061 | 0.711 ± 0.019 | 0.478 ± 0.029 |
| CNN + CBAM, mean pool | 0.479 ± 0.034 | 0.409 ± 0.061 | 0.636 ± 0.026 | 0.715 ± 0.015 | 0.519 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 62.6 | 110.4 | 25.6 | 51.4 |
| CNN + CBAM, mean pool | 70.8 | 102.2 | 28.0 | 49.0 |
