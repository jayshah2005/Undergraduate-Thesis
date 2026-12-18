# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.471 ± 0.136 | 0.377 ± 0.074 | 0.482 ± 0.158 | 0.081 ± 0.017 | 0.132 ± 0.022 |
| CNN + CBAM, mean pool | 0.562 ± 0.125 | 0.331 ± 0.132 | 0.589 ± 0.152 | 0.085 ± 0.018 | 0.133 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.8 | 16.2 | 116.0 | 108.0 |
| CNN + CBAM, mean pool | 8.6 | 17.4 | 92.0 | 132.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.510 ± 0.029 | 0.443 ± 0.042 | 0.660 ± 0.094 | 0.748 ± 0.046 | 0.555 ± 0.033 |
| CNN + CBAM, mean pool | 0.478 ± 0.052 | 0.400 ± 0.083 | 0.652 ± 0.019 | 0.717 ± 0.029 | 0.511 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76.6 | 96.4 | 26.2 | 50.8 |
| CNN + CBAM, mean pool | 69.2 | 103.8 | 26.8 | 50.2 |
