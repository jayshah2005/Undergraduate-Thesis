# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.520, 0.596] | 0.443 [0.393, 0.492] | 0.672 [0.617, 0.727] | 0.562 [0.511, 0.612] | 0.495 [0.447, 0.543] |
| small ResNet, mean pool | 0.584 [0.544, 0.620] | 0.484 [0.426, 0.533] | 0.680 [0.625, 0.734] | 0.590 [0.540, 0.640] | 0.532 [0.484, 0.577] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54 | 68 | 42 | 86 |
| small ResNet, mean pool | 59 | 63 | 41 | 87 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.652 [0.604, 0.700] | 0.511 [0.432, 0.591] | 0.728 [0.667, 0.784] | 0.506 [0.443, 0.577] | 0.508 [0.448, 0.568] |
| small ResNet, mean pool | 0.572 [0.520, 0.620] | 0.489 [0.409, 0.580] | 0.617 [0.549, 0.679] | 0.410 [0.351, 0.468] | 0.446 [0.380, 0.510] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45 | 43 | 44 | 118 |
| small ResNet, mean pool | 43 | 45 | 62 | 100 |
