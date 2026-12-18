# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.581 ± 0.188 | 0.338 ± 0.155 | 0.609 ± 0.226 | 0.109 ± 0.046 | 0.144 ± 0.020 |
| CNN + CBAM, mean pool | 0.558 ± 0.166 | 0.362 ± 0.212 | 0.581 ± 0.208 | 0.083 ± 0.032 | 0.132 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8.8 | 17.2 | 87.6 | 136.4 |
| CNN + CBAM, mean pool | 9.4 | 16.6 | 93.8 | 130.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.463 ± 0.015 | 0.386 ± 0.035 | 0.636 ± 0.059 | 0.706 ± 0.023 | 0.498 ± 0.028 |
| CNN + CBAM, mean pool | 0.475 ± 0.046 | 0.416 ± 0.097 | 0.608 ± 0.074 | 0.703 ± 0.013 | 0.518 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66.8 | 106.2 | 28.0 | 49.0 |
| CNN + CBAM, mean pool | 72.0 | 101.0 | 30.2 | 46.8 |
