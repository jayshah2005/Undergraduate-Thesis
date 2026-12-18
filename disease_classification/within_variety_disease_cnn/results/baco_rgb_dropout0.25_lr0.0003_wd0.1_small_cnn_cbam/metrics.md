# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.463 ± 0.081 | 0.505 ± 0.150 | 0.431 ± 0.101 | 0.398 ± 0.076 | 0.443 ± 0.105 |
| CNN + CBAM, mean pool | 0.477 ± 0.054 | 0.544 ± 0.331 | 0.426 ± 0.295 | 0.402 ± 0.101 | 0.432 ± 0.178 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 54.0 | 53.0 | 80.2 | 60.8 |
| CNN + CBAM, mean pool | 58.2 | 48.8 | 81.0 | 60.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.494 ± 0.026 | 0.399 ± 0.106 | 0.609 ± 0.084 | 0.546 ± 0.029 | 0.456 ± 0.079 |
| CNN + CBAM, mean pool | 0.516 ± 0.035 | 0.502 ± 0.115 | 0.533 ± 0.070 | 0.559 ± 0.025 | 0.525 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.8 | 81.2 | 44.2 | 68.8 |
| CNN + CBAM, mean pool | 67.8 | 67.2 | 52.8 | 60.2 |
