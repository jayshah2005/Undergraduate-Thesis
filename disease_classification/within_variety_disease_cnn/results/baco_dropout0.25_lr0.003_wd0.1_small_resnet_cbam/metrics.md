# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.577 [0.548, 0.605] | 0.626 [0.579, 0.673] | 0.539 [0.511, 0.574] | 0.508 [0.481, 0.533] | 0.561 [0.529, 0.592] |
| small ResNet + CBAM, mean pool | 0.569 [0.540, 0.601] | 0.607 [0.561, 0.654] | 0.539 [0.504, 0.582] | 0.500 [0.472, 0.530] | 0.549 [0.515, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 40 | 65 | 76 |
| small ResNet + CBAM, mean pool | 65 | 42 | 65 | 76 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.484 [0.444, 0.528] | 0.348 [0.289, 0.415] | 0.646 [0.584, 0.708] | 0.540 [0.481, 0.600] | 0.423 [0.364, 0.485] |
| small ResNet + CBAM, mean pool | 0.496 [0.448, 0.540] | 0.415 [0.356, 0.474] | 0.593 [0.522, 0.664] | 0.549 [0.491, 0.604] | 0.473 [0.416, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 47 | 88 | 40 | 73 |
| small ResNet + CBAM, mean pool | 56 | 79 | 46 | 67 |
