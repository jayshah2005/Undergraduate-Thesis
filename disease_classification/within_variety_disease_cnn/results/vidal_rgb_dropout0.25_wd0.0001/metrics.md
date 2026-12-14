# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.612 [0.576, 0.644] | 0.154 [0.115, 0.192] | 0.665 [0.625, 0.701] | 0.051 [0.036, 0.067] | 0.076 [0.055, 0.099] |
| CNN, mean pool | 0.560 [0.532, 0.588] | 0.192 [0.192, 0.192] | 0.603 [0.571, 0.634] | 0.053 [0.050, 0.057] | 0.083 [0.079, 0.088] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 4 | 22 | 75 | 149 |
| CNN, mean pool | 5 | 21 | 89 | 135 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.472 [0.428, 0.520] | 0.399 [0.347, 0.451] | 0.636 [0.545, 0.727] | 0.711 [0.653, 0.772] | 0.511 [0.460, 0.562] |
| CNN, mean pool | 0.472 [0.424, 0.520] | 0.393 [0.341, 0.445] | 0.649 [0.558, 0.740] | 0.716 [0.659, 0.779] | 0.507 [0.454, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 104 | 28 | 49 |
| CNN, mean pool | 68 | 105 | 27 | 50 |
