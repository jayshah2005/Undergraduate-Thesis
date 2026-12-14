# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.440 [0.400, 0.484] | 0.462 [0.308, 0.615] | 0.438 [0.393, 0.482] | 0.087 [0.060, 0.112] | 0.146 [0.101, 0.188] |
| small ResNet, mean pool | 0.332 [0.296, 0.372] | 0.577 [0.423, 0.731] | 0.304 [0.263, 0.344] | 0.088 [0.068, 0.107] | 0.152 [0.117, 0.187] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12 | 14 | 126 | 98 |
| small ResNet, mean pool | 15 | 11 | 156 | 68 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.456, 0.552] | 0.474 [0.416, 0.532] | 0.571 [0.494, 0.649] | 0.713 [0.667, 0.759] | 0.569 [0.516, 0.619] |
| small ResNet, mean pool | 0.520 [0.472, 0.568] | 0.514 [0.457, 0.572] | 0.532 [0.442, 0.623] | 0.712 [0.664, 0.758] | 0.597 [0.545, 0.645] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 82 | 91 | 33 | 44 |
| small ResNet, mean pool | 89 | 84 | 36 | 41 |
