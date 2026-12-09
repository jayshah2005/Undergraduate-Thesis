# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.520 [0.480, 0.560] | 0.423 [0.308, 0.538] | 0.531 [0.491, 0.576] | 0.095 [0.070, 0.120] | 0.155 [0.114, 0.196] |
| CNN, mean pool | 0.376 [0.344, 0.408] | 0.577 [0.500, 0.654] | 0.353 [0.317, 0.388] | 0.094 [0.080, 0.108] | 0.161 [0.138, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11 | 15 | 105 | 119 |
| CNN, mean pool | 15 | 11 | 145 | 79 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.488 [0.448, 0.524] | 0.503 [0.462, 0.549] | 0.455 [0.390, 0.506] | 0.674 [0.640, 0.705] | 0.576 [0.537, 0.614] |
| CNN, mean pool | 0.524 [0.476, 0.572] | 0.486 [0.428, 0.543] | 0.610 [0.532, 0.701] | 0.737 [0.688, 0.786] | 0.585 [0.532, 0.636] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 87 | 86 | 42 | 35 |
| CNN, mean pool | 84 | 89 | 30 | 47 |
