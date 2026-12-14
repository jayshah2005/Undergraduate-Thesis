# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.585 [0.560, 0.609] | 0.570 [0.523, 0.617] | 0.596 [0.567, 0.624] | 0.517 [0.491, 0.545] | 0.542 [0.509, 0.575] |
| small ResNet, mean pool | 0.560 [0.532, 0.589] | 0.439 [0.393, 0.486] | 0.652 [0.617, 0.688] | 0.490 [0.454, 0.526] | 0.463 [0.424, 0.502] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61 | 46 | 57 | 84 |
| small ResNet, mean pool | 47 | 60 | 49 | 92 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.512 [0.456, 0.569] | 0.548 [0.474, 0.622] | 0.469 [0.381, 0.558] | 0.552 [0.500, 0.606] | 0.550 [0.492, 0.606] |
| small ResNet, mean pool | 0.504 [0.468, 0.540] | 0.430 [0.378, 0.489] | 0.593 [0.540, 0.646] | 0.558 [0.514, 0.602] | 0.485 [0.436, 0.534] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74 | 61 | 60 | 53 |
| small ResNet, mean pool | 58 | 77 | 46 | 67 |
