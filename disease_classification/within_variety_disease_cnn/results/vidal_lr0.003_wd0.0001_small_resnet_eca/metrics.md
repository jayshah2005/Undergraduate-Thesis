# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.404 [0.364, 0.444] | 0.577 [0.500, 0.654] | 0.384 [0.339, 0.429] | 0.098 [0.083, 0.115] | 0.168 [0.142, 0.195] |
| small ResNet + ECA, mean pool | 0.516 [0.472, 0.560] | 0.269 [0.192, 0.346] | 0.545 [0.496, 0.594] | 0.064 [0.045, 0.087] | 0.104 [0.073, 0.140] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 15 | 11 | 138 | 86 |
| small ResNet + ECA, mean pool | 7 | 19 | 102 | 122 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.488 [0.444, 0.532] | 0.462 [0.410, 0.520] | 0.545 [0.468, 0.623] | 0.696 [0.651, 0.739] | 0.556 [0.505, 0.603] |
| small ResNet + ECA, mean pool | 0.532 [0.484, 0.576] | 0.509 [0.457, 0.561] | 0.584 [0.506, 0.662] | 0.733 [0.689, 0.776] | 0.601 [0.552, 0.647] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 80 | 93 | 35 | 42 |
| small ResNet + ECA, mean pool | 88 | 85 | 32 | 45 |
