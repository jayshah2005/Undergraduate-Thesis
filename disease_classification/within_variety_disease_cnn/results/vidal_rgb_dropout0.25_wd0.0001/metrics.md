# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.133 | 0.292 ± 0.140 | 0.585 ± 0.161 | 0.075 ± 0.017 | 0.117 ± 0.030 |
| CNN, mean pool | 0.546 ± 0.211 | 0.323 ± 0.186 | 0.571 ± 0.255 | 0.106 ± 0.071 | 0.129 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7.6 | 18.4 | 93.0 | 131.0 |
| CNN, mean pool | 8.4 | 17.6 | 96.0 | 128.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.466 ± 0.010 | 0.398 ± 0.022 | 0.621 ± 0.038 | 0.702 ± 0.015 | 0.507 ± 0.017 |
| CNN, mean pool | 0.461 ± 0.016 | 0.376 ± 0.029 | 0.652 ± 0.017 | 0.708 ± 0.010 | 0.490 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68.8 | 104.2 | 29.2 | 47.8 |
| CNN, mean pool | 65.0 | 108.0 | 26.8 | 50.2 |
