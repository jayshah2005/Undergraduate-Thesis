# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.532, 0.584] | 0.508 [0.484, 0.541] | 0.609 [0.562, 0.648] | 0.554 [0.522, 0.582] | 0.530 [0.506, 0.557] |
| small ResNet + ECA, mean pool | 0.580 [0.552, 0.608] | 0.615 [0.582, 0.639] | 0.547 [0.500, 0.594] | 0.564 [0.536, 0.592] | 0.588 [0.564, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62 | 60 | 50 | 78 |
| small ResNet + ECA, mean pool | 75 | 47 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.616 [0.568, 0.660] | 0.386 [0.295, 0.466] | 0.741 [0.685, 0.796] | 0.447 [0.368, 0.521] | 0.415 [0.331, 0.488] |
| small ResNet + ECA, mean pool | 0.560 [0.516, 0.604] | 0.523 [0.443, 0.602] | 0.580 [0.525, 0.636] | 0.404 [0.353, 0.452] | 0.455 [0.398, 0.510] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 34 | 54 | 42 | 120 |
| small ResNet + ECA, mean pool | 46 | 42 | 68 | 94 |
