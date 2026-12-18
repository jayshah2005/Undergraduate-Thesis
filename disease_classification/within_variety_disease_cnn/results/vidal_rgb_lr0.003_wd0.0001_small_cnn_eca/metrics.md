# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.430 ± 0.059 | 0.423 ± 0.141 | 0.430 ± 0.082 | 0.077 ± 0.015 | 0.131 ± 0.028 |
| CNN + ECA, mean pool | 0.506 ± 0.104 | 0.369 ± 0.126 | 0.521 ± 0.125 | 0.082 ± 0.023 | 0.133 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.0 | 15.0 | 127.6 | 96.4 |
| CNN + ECA, mean pool | 9.6 | 16.4 | 107.2 | 116.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.466 ± 0.015 | 0.393 ± 0.035 | 0.631 ± 0.040 | 0.706 ± 0.011 | 0.504 ± 0.029 |
| CNN + ECA, mean pool | 0.461 ± 0.021 | 0.384 ± 0.025 | 0.634 ± 0.056 | 0.703 ± 0.031 | 0.496 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68.0 | 105.0 | 28.4 | 48.6 |
| CNN + ECA, mean pool | 66.4 | 106.6 | 28.2 | 48.8 |
