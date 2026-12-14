# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.556 [0.532, 0.584] | 0.615 [0.582, 0.639] | 0.500 [0.453, 0.547] | 0.540 [0.517, 0.565] | 0.575 [0.551, 0.597] |
| CNN + ECA, mean pool | 0.544 [0.520, 0.568] | 0.615 [0.582, 0.639] | 0.477 [0.438, 0.516] | 0.528 [0.507, 0.551] | 0.568 [0.545, 0.590] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 75 | 47 | 64 | 64 |
| CNN + ECA, mean pool | 75 | 47 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.648 [0.604, 0.692] | 0.420 [0.330, 0.511] | 0.772 [0.716, 0.821] | 0.500 [0.422, 0.574] | 0.457 [0.372, 0.532] |
| CNN + ECA, mean pool | 0.580 [0.528, 0.632] | 0.500 [0.420, 0.580] | 0.623 [0.556, 0.685] | 0.419 [0.362, 0.479] | 0.456 [0.392, 0.518] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 37 | 51 | 37 | 125 |
| CNN + ECA, mean pool | 44 | 44 | 61 | 101 |
