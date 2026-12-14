# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.508 [0.468, 0.552] | 0.617 [0.561, 0.673] | 0.426 [0.369, 0.482] | 0.449 [0.417, 0.486] | 0.520 [0.482, 0.561] |
| small ResNet + ECA, mean pool | 0.500 [0.460, 0.540] | 0.654 [0.598, 0.710] | 0.383 [0.326, 0.440] | 0.446 [0.416, 0.477] | 0.530 [0.494, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66 | 41 | 81 | 60 |
| small ResNet + ECA, mean pool | 70 | 37 | 87 | 54 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.460 [0.419, 0.504] | 0.296 [0.237, 0.356] | 0.655 [0.593, 0.717] | 0.506 [0.438, 0.577] | 0.374 [0.310, 0.438] |
| small ResNet + ECA, mean pool | 0.504 [0.456, 0.552] | 0.393 [0.326, 0.459] | 0.637 [0.566, 0.708] | 0.564 [0.500, 0.625] | 0.463 [0.400, 0.524] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40 | 95 | 39 | 74 |
| small ResNet + ECA, mean pool | 53 | 82 | 41 | 72 |
