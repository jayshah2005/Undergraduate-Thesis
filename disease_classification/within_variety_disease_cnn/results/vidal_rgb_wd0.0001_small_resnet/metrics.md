# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.428 [0.400, 0.456] | 0.385 [0.308, 0.462] | 0.433 [0.406, 0.464] | 0.073 [0.057, 0.088] | 0.123 [0.096, 0.147] |
| small ResNet, mean pool | 0.432 [0.404, 0.460] | 0.346 [0.269, 0.385] | 0.442 [0.411, 0.473] | 0.067 [0.052, 0.078] | 0.113 [0.087, 0.129] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10 | 16 | 127 | 97 |
| small ResNet, mean pool | 9 | 17 | 125 | 99 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.496 [0.456, 0.536] | 0.486 [0.439, 0.532] | 0.519 [0.442, 0.597] | 0.694 [0.655, 0.734] | 0.571 [0.531, 0.612] |
| small ResNet, mean pool | 0.480 [0.436, 0.524] | 0.439 [0.393, 0.491] | 0.571 [0.481, 0.649] | 0.697 [0.650, 0.746] | 0.539 [0.493, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 84 | 89 | 37 | 40 |
| small ResNet, mean pool | 76 | 97 | 33 | 44 |
