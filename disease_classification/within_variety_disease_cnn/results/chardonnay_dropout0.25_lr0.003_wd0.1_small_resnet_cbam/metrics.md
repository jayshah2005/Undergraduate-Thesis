# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.540 [0.508, 0.572] | 0.607 [0.574, 0.639] | 0.477 [0.422, 0.531] | 0.525 [0.496, 0.554] | 0.563 [0.537, 0.587] |
| small ResNet + CBAM, mean pool | 0.560 [0.528, 0.592] | 0.525 [0.475, 0.574] | 0.594 [0.547, 0.641] | 0.552 [0.517, 0.588] | 0.538 [0.500, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74 | 48 | 67 | 61 |
| small ResNet + CBAM, mean pool | 64 | 58 | 52 | 76 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.576 [0.528, 0.624] | 0.489 [0.398, 0.568] | 0.623 [0.568, 0.685] | 0.413 [0.356, 0.469] | 0.448 [0.381, 0.510] |
| small ResNet + CBAM, mean pool | 0.620 [0.572, 0.668] | 0.420 [0.330, 0.511] | 0.728 [0.673, 0.784] | 0.457 [0.385, 0.530] | 0.438 [0.359, 0.511] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 43 | 45 | 61 | 101 |
| small ResNet + CBAM, mean pool | 37 | 51 | 44 | 118 |
