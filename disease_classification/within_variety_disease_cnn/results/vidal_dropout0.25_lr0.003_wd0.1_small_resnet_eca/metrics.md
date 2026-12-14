# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.344 [0.304, 0.388] | 0.538 [0.423, 0.654] | 0.321 [0.281, 0.366] | 0.084 [0.068, 0.101] | 0.146 [0.117, 0.175] |
| small ResNet + ECA, mean pool | 0.616 [0.572, 0.664] | 0.385 [0.269, 0.462] | 0.643 [0.594, 0.692] | 0.111 [0.082, 0.138] | 0.172 [0.127, 0.212] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14 | 12 | 152 | 72 |
| small ResNet + ECA, mean pool | 10 | 16 | 80 | 144 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.516 [0.464, 0.568] | 0.497 [0.434, 0.561] | 0.558 [0.468, 0.636] | 0.717 [0.669, 0.760] | 0.587 [0.530, 0.641] |
| small ResNet + ECA, mean pool | 0.500 [0.456, 0.544] | 0.503 [0.451, 0.555] | 0.494 [0.416, 0.558] | 0.690 [0.650, 0.727] | 0.582 [0.537, 0.627] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 86 | 87 | 34 | 43 |
| small ResNet + ECA, mean pool | 87 | 86 | 39 | 38 |
