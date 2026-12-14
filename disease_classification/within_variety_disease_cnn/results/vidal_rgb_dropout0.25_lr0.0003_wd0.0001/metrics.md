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
| CNN, attention pool | 0.444 [0.400, 0.492] | 0.358 [0.306, 0.416] | 0.636 [0.545, 0.727] | 0.689 [0.627, 0.753] | 0.471 [0.414, 0.526] |
| CNN, mean pool | 0.456 [0.412, 0.500] | 0.382 [0.329, 0.434] | 0.623 [0.532, 0.714] | 0.695 [0.638, 0.753] | 0.493 [0.440, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62 | 111 | 28 | 49 |
| CNN, mean pool | 66 | 107 | 29 | 48 |
