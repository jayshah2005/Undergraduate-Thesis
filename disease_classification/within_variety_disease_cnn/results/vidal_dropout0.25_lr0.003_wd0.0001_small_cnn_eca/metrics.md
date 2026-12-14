# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.504 [0.464, 0.544] | 0.231 [0.115, 0.346] | 0.536 [0.496, 0.580] | 0.055 [0.029, 0.080] | 0.088 [0.047, 0.130] |
| CNN + ECA, mean pool | 0.428 [0.384, 0.472] | 0.538 [0.462, 0.654] | 0.415 [0.366, 0.464] | 0.097 [0.082, 0.115] | 0.164 [0.140, 0.194] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6 | 20 | 104 | 120 |
| CNN + ECA, mean pool | 14 | 12 | 131 | 93 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.512 [0.468, 0.552] | 0.509 [0.457, 0.561] | 0.519 [0.442, 0.597] | 0.704 [0.664, 0.742] | 0.591 [0.542, 0.632] |
| CNN + ECA, mean pool | 0.524 [0.480, 0.568] | 0.526 [0.474, 0.578] | 0.519 [0.442, 0.597] | 0.711 [0.672, 0.748] | 0.605 [0.558, 0.649] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 88 | 85 | 37 | 40 |
| CNN + ECA, mean pool | 91 | 82 | 37 | 40 |
