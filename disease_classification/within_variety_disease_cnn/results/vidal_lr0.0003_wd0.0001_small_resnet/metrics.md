# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.340 [0.304, 0.376] | 0.577 [0.462, 0.692] | 0.312 [0.277, 0.353] | 0.089 [0.071, 0.104] | 0.154 [0.123, 0.181] |
| small ResNet, mean pool | 0.436 [0.400, 0.476] | 0.346 [0.231, 0.462] | 0.446 [0.406, 0.487] | 0.068 [0.045, 0.091] | 0.113 [0.075, 0.152] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 15 | 11 | 154 | 70 |
| small ResNet, mean pool | 9 | 17 | 124 | 100 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 [0.472, 0.556] | 0.491 [0.439, 0.543] | 0.571 [0.494, 0.649] | 0.720 [0.678, 0.763] | 0.584 [0.540, 0.627] |
| small ResNet, mean pool | 0.500 [0.456, 0.544] | 0.503 [0.451, 0.555] | 0.494 [0.416, 0.571] | 0.690 [0.648, 0.730] | 0.582 [0.536, 0.625] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 85 | 88 | 33 | 44 |
| small ResNet, mean pool | 87 | 86 | 39 | 38 |
