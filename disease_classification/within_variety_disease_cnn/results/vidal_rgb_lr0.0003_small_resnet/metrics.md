# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.564 [0.528, 0.600] | 0.231 [0.115, 0.346] | 0.603 [0.562, 0.643] | 0.063 [0.036, 0.094] | 0.099 [0.055, 0.148] |
| small ResNet, mean pool | 0.544 [0.504, 0.580] | 0.269 [0.154, 0.423] | 0.576 [0.536, 0.616] | 0.069 [0.040, 0.102] | 0.109 [0.063, 0.162] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 6 | 20 | 89 | 135 |
| small ResNet, mean pool | 7 | 19 | 95 | 129 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.432, 0.520] | 0.416 [0.364, 0.468] | 0.610 [0.519, 0.701] | 0.706 [0.653, 0.761] | 0.524 [0.473, 0.571] |
| small ResNet, mean pool | 0.488 [0.448, 0.528] | 0.457 [0.416, 0.503] | 0.558 [0.481, 0.636] | 0.699 [0.655, 0.743] | 0.552 [0.512, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 101 | 30 | 47 |
| small ResNet, mean pool | 79 | 94 | 34 | 43 |
