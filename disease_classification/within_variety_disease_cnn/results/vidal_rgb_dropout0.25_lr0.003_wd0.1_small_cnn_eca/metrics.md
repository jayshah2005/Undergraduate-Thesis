# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.494 ± 0.102 | 0.323 ± 0.150 | 0.514 ± 0.122 | 0.071 ± 0.029 | 0.115 ± 0.048 |
| CNN + ECA, mean pool | 0.462 ± 0.086 | 0.415 ± 0.092 | 0.468 ± 0.106 | 0.083 ± 0.005 | 0.137 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8.4 | 17.6 | 108.8 | 115.2 |
| CNN + ECA, mean pool | 10.8 | 15.2 | 119.2 | 104.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.479 ± 0.042 | 0.420 ± 0.073 | 0.613 ± 0.065 | 0.708 ± 0.028 | 0.524 ± 0.063 |
| CNN + ECA, mean pool | 0.464 ± 0.015 | 0.402 ± 0.022 | 0.603 ± 0.012 | 0.694 ± 0.012 | 0.509 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72.6 | 100.4 | 29.8 | 47.2 |
| CNN + ECA, mean pool | 69.6 | 103.4 | 30.6 | 46.4 |
