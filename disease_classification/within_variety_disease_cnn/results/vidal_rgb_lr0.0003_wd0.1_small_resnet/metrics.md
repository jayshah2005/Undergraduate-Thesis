# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.564 [0.532, 0.596] | 0.231 [0.192, 0.308] | 0.603 [0.567, 0.638] | 0.063 [0.050, 0.084] | 0.099 [0.079, 0.132] |
| small ResNet, mean pool | 0.604 [0.568, 0.640] | 0.192 [0.115, 0.269] | 0.652 [0.612, 0.688] | 0.060 [0.036, 0.089] | 0.092 [0.055, 0.137] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 6 | 20 | 89 | 135 |
| small ResNet, mean pool | 5 | 21 | 78 | 146 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.432, 0.520] | 0.422 [0.370, 0.474] | 0.597 [0.506, 0.688] | 0.702 [0.649, 0.755] | 0.527 [0.478, 0.573] |
| small ResNet, mean pool | 0.476 [0.432, 0.520] | 0.434 [0.387, 0.486] | 0.571 [0.494, 0.649] | 0.694 [0.645, 0.741] | 0.534 [0.486, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73 | 100 | 31 | 46 |
| small ResNet, mean pool | 75 | 98 | 33 | 44 |
