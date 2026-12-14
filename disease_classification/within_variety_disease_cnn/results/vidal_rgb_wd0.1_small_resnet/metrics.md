# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.412 [0.384, 0.444] | 0.385 [0.308, 0.462] | 0.415 [0.384, 0.451] | 0.071 [0.055, 0.086] | 0.120 [0.094, 0.145] |
| small ResNet, mean pool | 0.436 [0.412, 0.460] | 0.423 [0.385, 0.462] | 0.438 [0.411, 0.464] | 0.080 [0.071, 0.090] | 0.135 [0.120, 0.150] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10 | 16 | 131 | 93 |
| small ResNet, mean pool | 11 | 15 | 126 | 98 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 [0.444, 0.524] | 0.474 [0.434, 0.520] | 0.506 [0.428, 0.584] | 0.683 [0.642, 0.726] | 0.560 [0.523, 0.599] |
| small ResNet, mean pool | 0.488 [0.444, 0.532] | 0.445 [0.399, 0.497] | 0.584 [0.494, 0.662] | 0.706 [0.658, 0.755] | 0.546 [0.500, 0.592] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 82 | 91 | 38 | 39 |
| small ResNet, mean pool | 77 | 96 | 32 | 45 |
