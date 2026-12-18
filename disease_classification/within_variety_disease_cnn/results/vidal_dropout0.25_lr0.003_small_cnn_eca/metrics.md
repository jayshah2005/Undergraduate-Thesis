# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.428 ± 0.104 | 0.438 ± 0.084 | 0.427 ± 0.125 | 0.082 ± 0.002 | 0.137 ± 0.003 |
| CNN + ECA, mean pool | 0.434 ± 0.101 | 0.431 ± 0.142 | 0.435 ± 0.127 | 0.080 ± 0.016 | 0.134 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.4 | 14.6 | 128.4 | 95.6 |
| CNN + ECA, mean pool | 11.2 | 14.8 | 126.6 | 97.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.509 ± 0.047 | 0.488 ± 0.085 | 0.556 ± 0.080 | 0.711 ± 0.032 | 0.576 ± 0.063 |
| CNN + ECA, mean pool | 0.531 ± 0.020 | 0.516 ± 0.052 | 0.566 ± 0.055 | 0.728 ± 0.008 | 0.602 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 84.4 | 88.6 | 34.2 | 42.8 |
| CNN + ECA, mean pool | 89.2 | 83.8 | 33.4 | 43.6 |
