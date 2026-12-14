# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 [0.536, 0.592] | 0.525 [0.492, 0.566] | 0.602 [0.555, 0.641] | 0.557 [0.525, 0.587] | 0.540 [0.511, 0.570] |
| small ResNet + CBAM, mean pool | 0.560 [0.532, 0.584] | 0.516 [0.492, 0.549] | 0.602 [0.555, 0.648] | 0.553 [0.521, 0.583] | 0.534 [0.508, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64 | 58 | 51 | 77 |
| small ResNet + CBAM, mean pool | 63 | 59 | 51 | 77 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.592 [0.544, 0.640] | 0.466 [0.375, 0.545] | 0.660 [0.605, 0.716] | 0.427 [0.366, 0.489] | 0.446 [0.374, 0.508] |
| small ResNet + CBAM, mean pool | 0.592 [0.548, 0.640] | 0.432 [0.341, 0.511] | 0.679 [0.630, 0.729] | 0.422 [0.359, 0.488] | 0.427 [0.354, 0.495] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41 | 47 | 55 | 107 |
| small ResNet + CBAM, mean pool | 38 | 50 | 52 | 110 |
