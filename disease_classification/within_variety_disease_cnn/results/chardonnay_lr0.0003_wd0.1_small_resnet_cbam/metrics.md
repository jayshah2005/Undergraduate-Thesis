# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.568 [0.536, 0.604] | 0.541 [0.492, 0.590] | 0.594 [0.547, 0.641] | 0.559 [0.524, 0.595] | 0.550 [0.511, 0.587] |
| small ResNet + CBAM, mean pool | 0.532 [0.496, 0.568] | 0.566 [0.533, 0.607] | 0.500 [0.438, 0.562] | 0.519 [0.485, 0.552] | 0.541 [0.512, 0.570] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66 | 56 | 52 | 76 |
| small ResNet + CBAM, mean pool | 69 | 53 | 64 | 64 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.576 [0.524, 0.628] | 0.523 [0.432, 0.602] | 0.605 [0.537, 0.667] | 0.418 [0.363, 0.476] | 0.465 [0.400, 0.525] |
| small ResNet + CBAM, mean pool | 0.564 [0.512, 0.612] | 0.443 [0.364, 0.523] | 0.630 [0.568, 0.685] | 0.394 [0.333, 0.453] | 0.417 [0.348, 0.481] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 46 | 42 | 64 | 98 |
| small ResNet + CBAM, mean pool | 39 | 49 | 60 | 102 |
