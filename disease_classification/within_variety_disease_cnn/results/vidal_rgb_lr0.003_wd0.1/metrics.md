# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.416 [0.388, 0.444] | 0.385 [0.308, 0.462] | 0.420 [0.388, 0.451] | 0.071 [0.055, 0.086] | 0.120 [0.094, 0.145] |
| CNN, mean pool | 0.488 [0.456, 0.524] | 0.385 [0.269, 0.462] | 0.500 [0.464, 0.540] | 0.082 [0.061, 0.099] | 0.135 [0.101, 0.163] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 130 | 94 |
| CNN, mean pool | 10 | 16 | 112 | 112 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.480 [0.440, 0.520] | 0.451 [0.405, 0.497] | 0.545 [0.468, 0.636] | 0.690 [0.646, 0.737] | 0.545 [0.503, 0.588] |
| CNN, mean pool | 0.460 [0.412, 0.508] | 0.393 [0.341, 0.445] | 0.610 [0.519, 0.701] | 0.694 [0.636, 0.753] | 0.502 [0.448, 0.555] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 95 | 35 | 42 |
| CNN, mean pool | 68 | 105 | 30 | 47 |
