# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.452 [0.416, 0.492] | 0.269 [0.154, 0.385] | 0.473 [0.433, 0.513] | 0.056 [0.032, 0.082] | 0.093 [0.053, 0.136] |
| CNN + ECA, mean pool | 0.424 [0.400, 0.448] | 0.462 [0.462, 0.462] | 0.420 [0.393, 0.446] | 0.085 [0.081, 0.088] | 0.143 [0.138, 0.148] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 7 | 19 | 118 | 106 |
| CNN + ECA, mean pool | 12 | 14 | 130 | 94 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.520 [0.484, 0.560] | 0.532 [0.480, 0.584] | 0.494 [0.442, 0.532] | 0.702 [0.674, 0.729] | 0.605 [0.563, 0.645] |
| CNN + ECA, mean pool | 0.512 [0.472, 0.552] | 0.514 [0.462, 0.566] | 0.506 [0.429, 0.571] | 0.701 [0.662, 0.737] | 0.593 [0.549, 0.636] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 92 | 81 | 39 | 38 |
| CNN + ECA, mean pool | 89 | 84 | 38 | 39 |
