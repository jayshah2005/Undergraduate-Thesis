# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.648 [0.616, 0.676] | 0.192 [0.115, 0.269] | 0.701 [0.670, 0.732] | 0.069 [0.042, 0.100] | 0.102 [0.061, 0.147] |
| small ResNet, mean pool | 0.508 [0.464, 0.556] | 0.308 [0.192, 0.462] | 0.531 [0.482, 0.580] | 0.071 [0.043, 0.103] | 0.115 [0.071, 0.167] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 5 | 21 | 67 | 157 |
| small ResNet, mean pool | 8 | 18 | 105 | 119 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.456, 0.544] | 0.451 [0.399, 0.503] | 0.610 [0.519, 0.701] | 0.722 [0.670, 0.778] | 0.555 [0.505, 0.603] |
| small ResNet, mean pool | 0.476 [0.432, 0.520] | 0.428 [0.376, 0.474] | 0.584 [0.494, 0.675] | 0.698 [0.649, 0.750] | 0.530 [0.481, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78 | 95 | 30 | 47 |
| small ResNet, mean pool | 74 | 99 | 32 | 45 |
