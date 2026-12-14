# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.572 [0.536, 0.608] | 0.533 [0.484, 0.582] | 0.609 [0.555, 0.664] | 0.565 [0.526, 0.606] | 0.549 [0.508, 0.588] |
| CNN + CBAM, mean pool | 0.556 [0.524, 0.588] | 0.533 [0.484, 0.574] | 0.578 [0.531, 0.625] | 0.546 [0.512, 0.581] | 0.539 [0.502, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65 | 57 | 50 | 78 |
| CNN + CBAM, mean pool | 65 | 57 | 54 | 74 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.608 [0.556, 0.656] | 0.466 [0.375, 0.545] | 0.685 [0.617, 0.747] | 0.446 [0.378, 0.512] | 0.456 [0.382, 0.521] |
| CNN + CBAM, mean pool | 0.576 [0.524, 0.624] | 0.534 [0.443, 0.625] | 0.599 [0.537, 0.660] | 0.420 [0.364, 0.474] | 0.470 [0.404, 0.531] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41 | 47 | 51 | 111 |
| CNN + CBAM, mean pool | 47 | 41 | 65 | 97 |
