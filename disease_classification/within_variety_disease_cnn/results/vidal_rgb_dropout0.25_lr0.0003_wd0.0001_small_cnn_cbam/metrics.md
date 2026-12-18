# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.492 ± 0.148 | 0.415 ± 0.171 | 0.501 ± 0.181 | 0.087 ± 0.020 | 0.142 ± 0.037 |
| CNN + CBAM, mean pool | 0.520 ± 0.097 | 0.377 ± 0.137 | 0.537 ± 0.118 | 0.086 ± 0.020 | 0.139 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 10.8 | 15.2 | 111.8 | 112.2 |
| CNN + CBAM, mean pool | 9.8 | 16.2 | 103.8 | 120.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.469 ± 0.037 | 0.372 ± 0.071 | 0.686 ± 0.066 | 0.727 ± 0.027 | 0.489 ± 0.067 |
| CNN + CBAM, mean pool | 0.480 ± 0.044 | 0.402 ± 0.045 | 0.655 ± 0.058 | 0.722 ± 0.048 | 0.516 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.4 | 108.6 | 24.2 | 52.8 |
| CNN + CBAM, mean pool | 69.6 | 103.4 | 26.6 | 50.4 |
