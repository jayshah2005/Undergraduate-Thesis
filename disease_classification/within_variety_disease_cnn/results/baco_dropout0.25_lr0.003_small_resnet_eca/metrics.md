# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.581 [0.560, 0.601] | 0.682 [0.645, 0.710] | 0.504 [0.482, 0.532] | 0.510 [0.493, 0.528] | 0.584 [0.561, 0.606] |
| small ResNet + ECA, mean pool | 0.560 [0.532, 0.589] | 0.682 [0.645, 0.720] | 0.468 [0.426, 0.511] | 0.493 [0.468, 0.517] | 0.573 [0.543, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73 | 34 | 70 | 71 |
| small ResNet + ECA, mean pool | 73 | 34 | 75 | 66 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.508 [0.472, 0.540] | 0.444 [0.393, 0.496] | 0.584 [0.531, 0.628] | 0.561 [0.520, 0.598] | 0.496 [0.452, 0.537] |
| small ResNet + ECA, mean pool | 0.552 [0.504, 0.601] | 0.533 [0.459, 0.607] | 0.575 [0.504, 0.637] | 0.600 [0.549, 0.650] | 0.565 [0.506, 0.623] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60 | 75 | 47 | 66 |
| small ResNet + ECA, mean pool | 72 | 63 | 48 | 65 |
