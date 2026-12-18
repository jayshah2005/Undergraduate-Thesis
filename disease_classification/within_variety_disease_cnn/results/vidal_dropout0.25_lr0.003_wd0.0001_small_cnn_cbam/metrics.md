# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.549 ± 0.062 | 0.254 ± 0.070 | 0.583 ± 0.075 | 0.066 ± 0.012 | 0.104 ± 0.020 |
| CNN + CBAM, mean pool | 0.513 ± 0.166 | 0.415 ± 0.175 | 0.524 ± 0.203 | 0.093 ± 0.017 | 0.149 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 6.6 | 19.4 | 93.4 | 130.6 |
| CNN + CBAM, mean pool | 10.8 | 15.2 | 106.6 | 117.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.469 ± 0.043 | 0.409 ± 0.094 | 0.603 ± 0.091 | 0.697 ± 0.027 | 0.511 ± 0.082 |
| CNN + CBAM, mean pool | 0.506 ± 0.023 | 0.495 ± 0.070 | 0.530 ± 0.122 | 0.706 ± 0.033 | 0.578 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70.8 | 102.2 | 30.6 | 46.4 |
| CNN + CBAM, mean pool | 85.6 | 87.4 | 36.2 | 40.8 |
