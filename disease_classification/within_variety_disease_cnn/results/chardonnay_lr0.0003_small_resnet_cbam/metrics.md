# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.548 [0.512, 0.580] | 0.607 [0.574, 0.639] | 0.492 [0.437, 0.547] | 0.532 [0.500, 0.565] | 0.567 [0.537, 0.595] |
| small ResNet + CBAM, mean pool | 0.544 [0.508, 0.580] | 0.549 [0.500, 0.590] | 0.539 [0.484, 0.594] | 0.532 [0.496, 0.567] | 0.540 [0.502, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74 | 48 | 65 | 63 |
| small ResNet + CBAM, mean pool | 67 | 55 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.572 [0.520, 0.624] | 0.432 [0.341, 0.523] | 0.648 [0.586, 0.710] | 0.400 [0.333, 0.467] | 0.415 [0.341, 0.489] |
| small ResNet + CBAM, mean pool | 0.556 [0.508, 0.604] | 0.455 [0.364, 0.534] | 0.611 [0.549, 0.667] | 0.388 [0.330, 0.447] | 0.419 [0.350, 0.482] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38 | 50 | 57 | 105 |
| small ResNet + CBAM, mean pool | 40 | 48 | 63 | 99 |
