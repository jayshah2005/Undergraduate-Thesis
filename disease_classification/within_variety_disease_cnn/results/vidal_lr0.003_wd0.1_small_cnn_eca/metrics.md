# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.600 [0.552, 0.648] | 0.192 [0.077, 0.308] | 0.647 [0.598, 0.696] | 0.060 [0.024, 0.098] | 0.091 [0.036, 0.150] |
| CNN + ECA, mean pool | 0.508 [0.452, 0.560] | 0.462 [0.346, 0.577] | 0.513 [0.455, 0.567] | 0.099 [0.071, 0.128] | 0.163 [0.118, 0.209] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 5 | 21 | 79 | 145 |
| CNN + ECA, mean pool | 12 | 14 | 109 | 115 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.512 [0.468, 0.552] | 0.520 [0.462, 0.572] | 0.494 [0.429, 0.558] | 0.698 [0.659, 0.733] | 0.596 [0.549, 0.638] |
| CNN + ECA, mean pool | 0.516 [0.468, 0.564] | 0.509 [0.451, 0.572] | 0.532 [0.455, 0.610] | 0.710 [0.664, 0.750] | 0.593 [0.541, 0.641] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 90 | 83 | 39 | 38 |
| CNN + ECA, mean pool | 88 | 85 | 36 | 41 |
