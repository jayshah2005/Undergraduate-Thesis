# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.572 [0.540, 0.600] | 0.582 [0.541, 0.615] | 0.562 [0.516, 0.609] | 0.559 [0.528, 0.590] | 0.570 [0.540, 0.598] |
| small ResNet + ECA, mean pool | 0.560 [0.524, 0.596] | 0.590 [0.549, 0.623] | 0.531 [0.477, 0.594] | 0.545 [0.512, 0.583] | 0.567 [0.534, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71 | 51 | 56 | 72 |
| small ResNet + ECA, mean pool | 72 | 50 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.588 [0.540, 0.636] | 0.455 [0.364, 0.545] | 0.660 [0.599, 0.722] | 0.421 [0.356, 0.484] | 0.437 [0.364, 0.503] |
| small ResNet + ECA, mean pool | 0.580 [0.532, 0.628] | 0.511 [0.432, 0.591] | 0.617 [0.562, 0.679] | 0.421 [0.366, 0.474] | 0.462 [0.400, 0.520] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40 | 48 | 55 | 107 |
| small ResNet + ECA, mean pool | 45 | 43 | 62 | 100 |
