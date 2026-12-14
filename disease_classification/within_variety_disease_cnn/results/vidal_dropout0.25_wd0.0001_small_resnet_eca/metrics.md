# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.436 [0.388, 0.480] | 0.423 [0.308, 0.577] | 0.438 [0.388, 0.487] | 0.080 [0.056, 0.106] | 0.135 [0.095, 0.178] |
| small ResNet + ECA, mean pool | 0.356 [0.320, 0.396] | 0.500 [0.462, 0.577] | 0.339 [0.299, 0.380] | 0.081 [0.072, 0.094] | 0.139 [0.124, 0.161] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11 | 15 | 126 | 98 |
| small ResNet + ECA, mean pool | 13 | 13 | 148 | 76 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.428, 0.512] | 0.462 [0.410, 0.514] | 0.494 [0.416, 0.571] | 0.672 [0.629, 0.714] | 0.548 [0.500, 0.591] |
| small ResNet + ECA, mean pool | 0.496 [0.452, 0.536] | 0.532 [0.480, 0.578] | 0.416 [0.338, 0.494] | 0.672 [0.634, 0.707] | 0.594 [0.551, 0.632] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 80 | 93 | 39 | 38 |
| small ResNet + ECA, mean pool | 92 | 81 | 45 | 32 |
