# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.432 [0.392, 0.472] | 0.385 [0.231, 0.538] | 0.438 [0.397, 0.478] | 0.074 [0.048, 0.102] | 0.123 [0.079, 0.172] |
| small ResNet + CBAM, mean pool | 0.320 [0.288, 0.352] | 0.692 [0.577, 0.808] | 0.277 [0.241, 0.312] | 0.100 [0.083, 0.118] | 0.175 [0.146, 0.206] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 126 | 98 |
| small ResNet + CBAM, mean pool | 18 | 8 | 162 | 62 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 [0.464, 0.552] | 0.497 [0.445, 0.549] | 0.532 [0.455, 0.610] | 0.705 [0.664, 0.746] | 0.583 [0.537, 0.625] |
| small ResNet + CBAM, mean pool | 0.460 [0.420, 0.500] | 0.399 [0.353, 0.445] | 0.597 [0.519, 0.688] | 0.690 [0.641, 0.743] | 0.505 [0.459, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 86 | 87 | 36 | 41 |
| small ResNet + CBAM, mean pool | 69 | 104 | 31 | 46 |
