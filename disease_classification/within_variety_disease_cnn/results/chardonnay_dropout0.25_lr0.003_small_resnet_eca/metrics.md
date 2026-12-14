# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.532, 0.588] | 0.582 [0.549, 0.615] | 0.539 [0.492, 0.586] | 0.546 [0.518, 0.576] | 0.563 [0.536, 0.591] |
| small ResNet + ECA, mean pool | 0.572 [0.544, 0.600] | 0.607 [0.566, 0.648] | 0.539 [0.492, 0.586] | 0.556 [0.529, 0.585] | 0.580 [0.550, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71 | 51 | 59 | 69 |
| small ResNet + ECA, mean pool | 74 | 48 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.564 [0.512, 0.616] | 0.477 [0.398, 0.557] | 0.611 [0.549, 0.673] | 0.400 [0.343, 0.458] | 0.435 [0.371, 0.495] |
| small ResNet + ECA, mean pool | 0.644 [0.596, 0.692] | 0.409 [0.307, 0.500] | 0.772 [0.716, 0.827] | 0.493 [0.408, 0.577] | 0.447 [0.360, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42 | 46 | 63 | 99 |
| small ResNet + ECA, mean pool | 36 | 52 | 37 | 125 |
