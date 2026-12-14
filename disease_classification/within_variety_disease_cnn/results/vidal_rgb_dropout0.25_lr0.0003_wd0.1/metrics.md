# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 [0.484, 0.540] | 0.462 [0.385, 0.538] | 0.518 [0.487, 0.545] | 0.100 [0.083, 0.119] | 0.164 [0.137, 0.194] |
| CNN, mean pool | 0.668 [0.640, 0.696] | 0.231 [0.154, 0.308] | 0.719 [0.692, 0.746] | 0.087 [0.057, 0.118] | 0.126 [0.083, 0.172] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12 | 14 | 108 | 116 |
| CNN, mean pool | 6 | 20 | 63 | 161 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.448 [0.400, 0.496] | 0.364 [0.312, 0.422] | 0.636 [0.545, 0.727] | 0.692 [0.632, 0.753] | 0.477 [0.420, 0.531] |
| CNN, mean pool | 0.460 [0.416, 0.504] | 0.399 [0.347, 0.451] | 0.597 [0.506, 0.688] | 0.690 [0.636, 0.747] | 0.505 [0.456, 0.554] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63 | 110 | 28 | 49 |
| CNN, mean pool | 69 | 104 | 31 | 46 |
