# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.438 ± 0.129 | 0.500 ± 0.105 | 0.431 ± 0.153 | 0.095 ± 0.019 | 0.158 ± 0.027 |
| CNN + ECA, mean pool | 0.543 ± 0.131 | 0.438 ± 0.114 | 0.555 ± 0.159 | 0.106 ± 0.016 | 0.168 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 13.0 | 13.0 | 127.4 | 96.6 |
| CNN + ECA, mean pool | 11.4 | 14.6 | 99.6 | 124.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.446 ± 0.016 | 0.401 ± 0.031 | 0.548 ± 0.037 | 0.666 ± 0.015 | 0.500 ± 0.026 |
| CNN + ECA, mean pool | 0.494 ± 0.022 | 0.472 ± 0.035 | 0.543 ± 0.043 | 0.699 ± 0.020 | 0.563 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.4 | 103.6 | 34.8 | 42.2 |
| CNN + ECA, mean pool | 81.6 | 91.4 | 35.2 | 41.8 |
