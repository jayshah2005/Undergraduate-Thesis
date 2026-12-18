# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.559 ± 0.074 | 0.431 ± 0.100 | 0.574 ± 0.091 | 0.105 ± 0.012 | 0.168 ± 0.022 |
| CNN + CBAM, mean pool | 0.478 ± 0.077 | 0.415 ± 0.050 | 0.485 ± 0.089 | 0.087 ± 0.013 | 0.143 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.2 | 14.8 | 95.4 | 128.6 |
| CNN + CBAM, mean pool | 10.8 | 15.2 | 115.4 | 108.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.470 ± 0.005 | 0.440 ± 0.049 | 0.538 ± 0.096 | 0.684 ± 0.020 | 0.534 ± 0.029 |
| CNN + CBAM, mean pool | 0.503 ± 0.066 | 0.472 ± 0.140 | 0.574 ± 0.127 | 0.712 ± 0.039 | 0.559 ± 0.106 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76.2 | 96.8 | 35.6 | 41.4 |
| CNN + CBAM, mean pool | 81.6 | 91.4 | 32.8 | 44.2 |
