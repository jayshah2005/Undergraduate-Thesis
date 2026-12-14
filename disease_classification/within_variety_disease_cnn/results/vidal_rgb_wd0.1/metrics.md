# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.376 [0.344, 0.408] | 0.538 [0.462, 0.615] | 0.357 [0.321, 0.393] | 0.089 [0.076, 0.103] | 0.152 [0.130, 0.177] |
| CNN, mean pool | 0.552 [0.524, 0.580] | 0.192 [0.192, 0.192] | 0.594 [0.562, 0.625] | 0.052 [0.049, 0.056] | 0.082 [0.078, 0.087] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 14 | 12 | 144 | 80 |
| CNN, mean pool | 5 | 21 | 91 | 133 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.428, 0.524] | 0.393 [0.341, 0.445] | 0.662 [0.571, 0.753] | 0.723 [0.663, 0.787] | 0.509 [0.456, 0.564] |
| CNN, mean pool | 0.464 [0.420, 0.512] | 0.399 [0.347, 0.457] | 0.610 [0.519, 0.701] | 0.697 [0.642, 0.755] | 0.507 [0.456, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68 | 105 | 26 | 51 |
| CNN, mean pool | 69 | 104 | 30 | 47 |
