# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.404 [0.364, 0.444] | 0.577 [0.462, 0.692] | 0.384 [0.339, 0.424] | 0.098 [0.081, 0.118] | 0.168 [0.138, 0.201] |
| small ResNet + ECA, mean pool | 0.336 [0.300, 0.372] | 0.654 [0.577, 0.692] | 0.299 [0.259, 0.339] | 0.098 [0.086, 0.107] | 0.170 [0.149, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 15 | 11 | 138 | 86 |
| small ResNet + ECA, mean pool | 17 | 9 | 157 | 67 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.456 [0.416, 0.496] | 0.410 [0.364, 0.462] | 0.558 [0.481, 0.623] | 0.676 [0.630, 0.720] | 0.511 [0.465, 0.559] |
| small ResNet + ECA, mean pool | 0.508 [0.460, 0.552] | 0.520 [0.468, 0.572] | 0.481 [0.390, 0.571] | 0.692 [0.652, 0.734] | 0.594 [0.547, 0.638] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71 | 102 | 34 | 43 |
| small ResNet + ECA, mean pool | 90 | 83 | 40 | 37 |
