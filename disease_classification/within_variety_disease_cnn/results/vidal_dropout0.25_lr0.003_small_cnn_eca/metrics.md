# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.492 [0.448, 0.536] | 0.423 [0.308, 0.577] | 0.500 [0.451, 0.549] | 0.089 [0.064, 0.116] | 0.148 [0.105, 0.192] |
| CNN + ECA, mean pool | 0.448 [0.408, 0.488] | 0.308 [0.230, 0.385] | 0.464 [0.420, 0.509] | 0.062 [0.043, 0.081] | 0.104 [0.072, 0.134] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11 | 15 | 112 | 112 |
| CNN + ECA, mean pool | 8 | 18 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.516 [0.468, 0.564] | 0.491 [0.428, 0.549] | 0.571 [0.494, 0.649] | 0.720 [0.672, 0.764] | 0.584 [0.531, 0.633] |
| CNN + ECA, mean pool | 0.528 [0.480, 0.572] | 0.520 [0.462, 0.572] | 0.545 [0.468, 0.623] | 0.720 [0.678, 0.762] | 0.604 [0.555, 0.647] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 85 | 88 | 33 | 44 |
| CNN + ECA, mean pool | 90 | 83 | 35 | 42 |
