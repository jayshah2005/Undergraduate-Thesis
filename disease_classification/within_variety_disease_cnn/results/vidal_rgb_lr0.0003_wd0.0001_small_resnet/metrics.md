# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.620 [0.588, 0.652] | 0.154 [0.115, 0.231] | 0.674 [0.638, 0.710] | 0.052 [0.037, 0.079] | 0.078 [0.056, 0.118] |
| small ResNet, mean pool | 0.600 [0.564, 0.632] | 0.231 [0.154, 0.346] | 0.643 [0.607, 0.679] | 0.070 [0.043, 0.101] | 0.107 [0.068, 0.155] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 4 | 22 | 73 | 151 |
| small ResNet, mean pool | 6 | 20 | 80 | 144 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.468 [0.424, 0.512] | 0.416 [0.364, 0.468] | 0.584 [0.494, 0.675] | 0.692 [0.641, 0.745] | 0.520 [0.469, 0.567] |
| small ResNet, mean pool | 0.492 [0.448, 0.536] | 0.439 [0.393, 0.486] | 0.610 [0.519, 0.701] | 0.717 [0.667, 0.771] | 0.545 [0.498, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 101 | 32 | 45 |
| small ResNet, mean pool | 76 | 97 | 30 | 47 |
