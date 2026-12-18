# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.560 ± 0.081 | 0.362 ± 0.070 | 0.583 ± 0.097 | 0.093 ± 0.010 | 0.146 ± 0.011 |
| CNN + ECA, mean pool | 0.528 ± 0.078 | 0.423 ± 0.198 | 0.540 ± 0.106 | 0.094 ± 0.027 | 0.152 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.4 | 16.6 | 93.4 | 130.6 |
| CNN + ECA, mean pool | 11.0 | 15.0 | 103.0 | 121.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.462 ± 0.035 | 0.395 ± 0.074 | 0.613 ± 0.076 | 0.697 ± 0.026 | 0.501 ± 0.059 |
| CNN + ECA, mean pool | 0.465 ± 0.012 | 0.402 ± 0.037 | 0.605 ± 0.056 | 0.697 ± 0.015 | 0.509 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68.4 | 104.6 | 29.8 | 47.2 |
| CNN + ECA, mean pool | 69.6 | 103.4 | 30.4 | 46.6 |
