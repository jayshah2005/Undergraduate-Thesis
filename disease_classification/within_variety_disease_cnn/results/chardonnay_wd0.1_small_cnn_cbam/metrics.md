# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.532, 0.584] | 0.484 [0.443, 0.525] | 0.633 [0.594, 0.664] | 0.557 [0.524, 0.586] | 0.518 [0.482, 0.549] |
| CNN + CBAM, mean pool | 0.536 [0.504, 0.568] | 0.459 [0.410, 0.500] | 0.609 [0.562, 0.648] | 0.528 [0.491, 0.564] | 0.491 [0.450, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 59 | 63 | 47 | 81 |
| CNN + CBAM, mean pool | 56 | 66 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.508, 0.612] | 0.489 [0.398, 0.568] | 0.599 [0.531, 0.667] | 0.398 [0.340, 0.455] | 0.439 [0.372, 0.500] |
| CNN + CBAM, mean pool | 0.644 [0.600, 0.688] | 0.523 [0.454, 0.602] | 0.710 [0.654, 0.772] | 0.495 [0.437, 0.558] | 0.508 [0.447, 0.565] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 43 | 45 | 65 | 97 |
| CNN + CBAM, mean pool | 46 | 42 | 47 | 115 |
