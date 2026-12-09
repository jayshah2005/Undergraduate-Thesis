# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.600 [0.560, 0.636] | 0.231 [0.192, 0.308] | 0.643 [0.598, 0.683] | 0.070 [0.054, 0.093] | 0.107 [0.085, 0.143] |
| CNN, mean pool | 0.476 [0.436, 0.520] | 0.423 [0.308, 0.538] | 0.482 [0.438, 0.527] | 0.087 [0.061, 0.113] | 0.144 [0.101, 0.188] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6 | 20 | 80 | 144 |
| CNN, mean pool | 11 | 15 | 116 | 108 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.488 [0.444, 0.532] | 0.457 [0.405, 0.509] | 0.558 [0.468, 0.636] | 0.699 [0.652, 0.745] | 0.552 [0.502, 0.599] |
| CNN, mean pool | 0.508 [0.464, 0.548] | 0.514 [0.462, 0.561] | 0.494 [0.416, 0.571] | 0.695 [0.656, 0.736] | 0.591 [0.546, 0.632] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 79 | 94 | 34 | 43 |
| CNN, mean pool | 89 | 84 | 39 | 38 |
