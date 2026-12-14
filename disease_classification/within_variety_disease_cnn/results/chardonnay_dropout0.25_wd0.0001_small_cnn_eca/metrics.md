# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.576 [0.544, 0.608] | 0.557 [0.508, 0.598] | 0.594 [0.547, 0.641] | 0.567 [0.532, 0.600] | 0.562 [0.525, 0.597] |
| CNN + ECA, mean pool | 0.548 [0.520, 0.576] | 0.590 [0.557, 0.623] | 0.508 [0.469, 0.555] | 0.533 [0.507, 0.560] | 0.560 [0.533, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68 | 54 | 52 | 76 |
| CNN + ECA, mean pool | 72 | 50 | 63 | 65 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.572 [0.524, 0.620] | 0.523 [0.443, 0.602] | 0.599 [0.543, 0.660] | 0.414 [0.364, 0.466] | 0.462 [0.402, 0.517] |
| CNN + ECA, mean pool | 0.612 [0.564, 0.660] | 0.511 [0.432, 0.591] | 0.667 [0.611, 0.722] | 0.455 [0.396, 0.515] | 0.481 [0.415, 0.541] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46 | 42 | 65 | 97 |
| CNN + ECA, mean pool | 45 | 43 | 54 | 108 |
