# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 [0.484, 0.540] | 0.462 [0.385, 0.538] | 0.518 [0.487, 0.545] | 0.100 [0.083, 0.119] | 0.164 [0.137, 0.194] |
| CNN, mean pool | 0.672 [0.648, 0.700] | 0.231 [0.154, 0.308] | 0.723 [0.696, 0.750] | 0.088 [0.058, 0.121] | 0.128 [0.084, 0.174] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12 | 14 | 108 | 116 |
| CNN, mean pool | 6 | 20 | 62 | 162 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.452 [0.408, 0.496] | 0.370 [0.318, 0.422] | 0.636 [0.545, 0.727] | 0.696 [0.635, 0.757] | 0.483 [0.427, 0.535] |
| CNN, mean pool | 0.464 [0.420, 0.508] | 0.399 [0.347, 0.451] | 0.610 [0.519, 0.701] | 0.697 [0.641, 0.753] | 0.507 [0.457, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64 | 109 | 28 | 49 |
| CNN, mean pool | 69 | 104 | 30 | 47 |
