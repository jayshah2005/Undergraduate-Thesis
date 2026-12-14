# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 [0.444, 0.520] | 0.346 [0.231, 0.462] | 0.500 [0.460, 0.540] | 0.074 [0.051, 0.101] | 0.122 [0.083, 0.166] |
| small ResNet, mean pool | 0.416 [0.372, 0.460] | 0.423 [0.308, 0.538] | 0.415 [0.371, 0.460] | 0.077 [0.055, 0.100] | 0.131 [0.093, 0.170] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 9 | 17 | 112 | 112 |
| small ResNet, mean pool | 11 | 15 | 131 | 93 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.428, 0.524] | 0.416 [0.358, 0.474] | 0.610 [0.519, 0.701] | 0.706 [0.651, 0.767] | 0.524 [0.468, 0.577] |
| small ResNet, mean pool | 0.472 [0.432, 0.508] | 0.451 [0.405, 0.497] | 0.519 [0.442, 0.597] | 0.678 [0.636, 0.718] | 0.542 [0.500, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 101 | 30 | 47 |
| small ResNet, mean pool | 78 | 95 | 37 | 40 |
