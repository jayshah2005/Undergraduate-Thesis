# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.652 [0.620, 0.680] | 0.192 [0.115, 0.269] | 0.705 [0.674, 0.737] | 0.070 [0.042, 0.103] | 0.103 [0.062, 0.149] |
| small ResNet, mean pool | 0.500 [0.456, 0.544] | 0.308 [0.192, 0.462] | 0.522 [0.473, 0.571] | 0.070 [0.042, 0.101] | 0.113 [0.069, 0.166] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 5 | 21 | 66 | 158 |
| small ResNet, mean pool | 8 | 18 | 107 | 117 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.428, 0.524] | 0.416 [0.358, 0.474] | 0.610 [0.519, 0.701] | 0.706 [0.653, 0.765] | 0.524 [0.468, 0.578] |
| small ResNet, mean pool | 0.480 [0.436, 0.528] | 0.428 [0.376, 0.480] | 0.597 [0.506, 0.688] | 0.705 [0.655, 0.760] | 0.532 [0.483, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 101 | 30 | 47 |
| small ResNet, mean pool | 74 | 99 | 31 | 46 |
