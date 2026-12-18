# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.466 ± 0.100 | 0.423 ± 0.178 | 0.471 ± 0.129 | 0.083 ± 0.022 | 0.138 ± 0.039 |
| CNN + CBAM, mean pool | 0.522 ± 0.167 | 0.392 ± 0.206 | 0.537 ± 0.209 | 0.087 ± 0.014 | 0.139 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.0 | 15.0 | 118.4 | 105.6 |
| CNN + CBAM, mean pool | 10.2 | 15.8 | 103.8 | 120.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.504 ± 0.061 | 0.446 ± 0.104 | 0.634 ± 0.083 | 0.730 ± 0.041 | 0.549 ± 0.087 |
| CNN + CBAM, mean pool | 0.494 ± 0.038 | 0.407 ± 0.032 | 0.691 ± 0.068 | 0.748 ± 0.052 | 0.527 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 77.2 | 95.8 | 28.2 | 48.8 |
| CNN + CBAM, mean pool | 70.4 | 102.6 | 23.8 | 53.2 |
