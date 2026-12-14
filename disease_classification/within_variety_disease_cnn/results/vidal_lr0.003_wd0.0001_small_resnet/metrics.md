# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.488 [0.444, 0.528] | 0.269 [0.192, 0.346] | 0.513 [0.469, 0.558] | 0.060 [0.043, 0.080] | 0.099 [0.070, 0.130] |
| small ResNet, mean pool | 0.544 [0.496, 0.596] | 0.462 [0.346, 0.577] | 0.554 [0.500, 0.607] | 0.107 [0.080, 0.136] | 0.174 [0.129, 0.221] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7 | 19 | 109 | 115 |
| small ResNet, mean pool | 12 | 14 | 100 | 124 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.536 [0.488, 0.584] | 0.543 [0.486, 0.601] | 0.519 [0.442, 0.597] | 0.718 [0.677, 0.756] | 0.618 [0.567, 0.667] |
| small ResNet, mean pool | 0.500 [0.448, 0.548] | 0.474 [0.410, 0.532] | 0.558 [0.468, 0.636] | 0.707 [0.658, 0.755] | 0.567 [0.513, 0.620] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 94 | 79 | 37 | 40 |
| small ResNet, mean pool | 82 | 91 | 34 | 43 |
