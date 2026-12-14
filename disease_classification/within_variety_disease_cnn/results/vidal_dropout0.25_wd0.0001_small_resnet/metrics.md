# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.448 [0.412, 0.492] | 0.500 [0.462, 0.577] | 0.442 [0.402, 0.487] | 0.094 [0.083, 0.110] | 0.159 [0.141, 0.185] |
| small ResNet, mean pool | 0.464 [0.416, 0.516] | 0.385 [0.269, 0.538] | 0.473 [0.424, 0.527] | 0.078 [0.054, 0.107] | 0.130 [0.090, 0.177] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 13 | 13 | 125 | 99 |
| small ResNet, mean pool | 10 | 16 | 118 | 106 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 [0.504, 0.608] | 0.526 [0.462, 0.584] | 0.623 [0.532, 0.727] | 0.758 [0.707, 0.813] | 0.621 [0.567, 0.673] |
| small ResNet, mean pool | 0.508 [0.460, 0.556] | 0.468 [0.405, 0.526] | 0.597 [0.519, 0.675] | 0.723 [0.673, 0.769] | 0.568 [0.509, 0.620] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 91 | 82 | 29 | 48 |
| small ResNet, mean pool | 81 | 92 | 31 | 46 |
