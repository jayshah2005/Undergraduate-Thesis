# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.436 [0.396, 0.476] | 0.423 [0.308, 0.538] | 0.438 [0.397, 0.478] | 0.080 [0.058, 0.103] | 0.135 [0.098, 0.174] |
| small ResNet + CBAM, mean pool | 0.308 [0.276, 0.340] | 0.538 [0.423, 0.654] | 0.281 [0.250, 0.317] | 0.080 [0.063, 0.097] | 0.139 [0.110, 0.168] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11 | 15 | 126 | 98 |
| small ResNet + CBAM, mean pool | 14 | 12 | 161 | 63 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 [0.456, 0.536] | 0.474 [0.422, 0.526] | 0.545 [0.480, 0.610] | 0.701 [0.661, 0.739] | 0.566 [0.519, 0.610] |
| small ResNet + CBAM, mean pool | 0.520 [0.480, 0.556] | 0.526 [0.474, 0.572] | 0.506 [0.442, 0.571] | 0.705 [0.672, 0.736] | 0.603 [0.561, 0.641] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 82 | 91 | 35 | 42 |
| small ResNet + CBAM, mean pool | 91 | 82 | 38 | 39 |
