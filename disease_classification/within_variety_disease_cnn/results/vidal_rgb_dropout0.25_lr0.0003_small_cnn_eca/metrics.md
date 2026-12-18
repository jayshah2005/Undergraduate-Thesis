# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.547 ± 0.145 | 0.362 ± 0.190 | 0.569 ± 0.183 | 0.086 ± 0.017 | 0.136 ± 0.033 |
| CNN + ECA, mean pool | 0.563 ± 0.078 | 0.277 ± 0.137 | 0.596 ± 0.097 | 0.072 ± 0.023 | 0.114 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.4 | 16.6 | 96.6 | 127.4 |
| CNN + ECA, mean pool | 7.2 | 18.8 | 90.4 | 133.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.445 ± 0.027 | 0.339 ± 0.059 | 0.683 ± 0.046 | 0.705 ± 0.010 | 0.455 ± 0.058 |
| CNN + ECA, mean pool | 0.464 ± 0.017 | 0.379 ± 0.040 | 0.655 ± 0.051 | 0.712 ± 0.015 | 0.494 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58.6 | 114.4 | 24.4 | 52.6 |
| CNN + ECA, mean pool | 65.6 | 107.4 | 26.6 | 50.4 |
