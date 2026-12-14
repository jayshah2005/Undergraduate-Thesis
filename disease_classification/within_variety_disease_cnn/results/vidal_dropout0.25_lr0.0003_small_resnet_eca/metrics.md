# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.368 [0.332, 0.408] | 0.538 [0.423, 0.654] | 0.348 [0.308, 0.388] | 0.087 [0.071, 0.104] | 0.151 [0.121, 0.180] |
| small ResNet + ECA, mean pool | 0.456 [0.416, 0.500] | 0.500 [0.346, 0.654] | 0.451 [0.406, 0.496] | 0.096 [0.069, 0.124] | 0.160 [0.115, 0.208] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14 | 12 | 146 | 78 |
| small ResNet + ECA, mean pool | 13 | 13 | 123 | 101 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.488 [0.444, 0.532] | 0.439 [0.387, 0.491] | 0.597 [0.519, 0.688] | 0.710 [0.663, 0.759] | 0.543 [0.494, 0.589] |
| small ResNet + ECA, mean pool | 0.532 [0.484, 0.580] | 0.509 [0.451, 0.566] | 0.584 [0.494, 0.675] | 0.733 [0.684, 0.783] | 0.601 [0.549, 0.649] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 76 | 97 | 31 | 46 |
| small ResNet + ECA, mean pool | 88 | 85 | 32 | 45 |
