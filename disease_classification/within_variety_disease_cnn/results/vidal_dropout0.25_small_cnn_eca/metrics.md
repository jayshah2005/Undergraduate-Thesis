# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.480 [0.436, 0.524] | 0.385 [0.269, 0.538] | 0.491 [0.446, 0.536] | 0.081 [0.055, 0.109] | 0.133 [0.092, 0.179] |
| CNN + ECA, mean pool | 0.484 [0.444, 0.524] | 0.346 [0.231, 0.462] | 0.500 [0.455, 0.545] | 0.074 [0.051, 0.100] | 0.122 [0.083, 0.164] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10 | 16 | 114 | 110 |
| CNN + ECA, mean pool | 9 | 17 | 112 | 112 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 [0.456, 0.540] | 0.497 [0.451, 0.543] | 0.506 [0.429, 0.584] | 0.694 [0.651, 0.733] | 0.579 [0.533, 0.618] |
| CNN + ECA, mean pool | 0.488 [0.448, 0.528] | 0.486 [0.445, 0.532] | 0.494 [0.416, 0.571] | 0.683 [0.643, 0.724] | 0.568 [0.527, 0.606] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 86 | 87 | 38 | 39 |
| CNN + ECA, mean pool | 84 | 89 | 39 | 38 |
