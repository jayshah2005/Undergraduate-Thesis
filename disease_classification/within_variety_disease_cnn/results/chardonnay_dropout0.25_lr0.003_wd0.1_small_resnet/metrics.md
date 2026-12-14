# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.528 [0.504, 0.548] | 0.639 [0.615, 0.664] | 0.422 [0.391, 0.453] | 0.513 [0.494, 0.530] | 0.569 [0.548, 0.587] |
| small ResNet, mean pool | 0.544 [0.512, 0.576] | 0.574 [0.533, 0.615] | 0.516 [0.469, 0.562] | 0.530 [0.500, 0.564] | 0.551 [0.516, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78 | 44 | 74 | 54 |
| small ResNet, mean pool | 70 | 52 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.568 [0.520, 0.612] | 0.534 [0.454, 0.614] | 0.586 [0.531, 0.642] | 0.412 [0.361, 0.461] | 0.465 [0.402, 0.522] |
| small ResNet, mean pool | 0.608 [0.560, 0.660] | 0.443 [0.352, 0.534] | 0.698 [0.636, 0.759] | 0.443 [0.376, 0.519] | 0.443 [0.370, 0.515] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 47 | 41 | 67 | 95 |
| small ResNet, mean pool | 39 | 49 | 49 | 113 |
