# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.449 ± 0.093 | 0.369 ± 0.162 | 0.458 ± 0.119 | 0.071 ± 0.022 | 0.119 ± 0.039 |
| CNN + CBAM, mean pool | 0.454 ± 0.072 | 0.423 ± 0.186 | 0.457 ± 0.098 | 0.080 ± 0.025 | 0.134 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.6 | 16.4 | 121.4 | 102.6 |
| CNN + CBAM, mean pool | 11.0 | 15.0 | 121.6 | 102.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.472 ± 0.042 | 0.415 ± 0.111 | 0.600 ± 0.114 | 0.701 ± 0.011 | 0.514 ± 0.088 |
| CNN + CBAM, mean pool | 0.505 ± 0.031 | 0.496 ± 0.072 | 0.525 ± 0.103 | 0.703 ± 0.030 | 0.578 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71.8 | 101.2 | 30.8 | 46.2 |
| CNN + CBAM, mean pool | 85.8 | 87.2 | 36.6 | 40.4 |
