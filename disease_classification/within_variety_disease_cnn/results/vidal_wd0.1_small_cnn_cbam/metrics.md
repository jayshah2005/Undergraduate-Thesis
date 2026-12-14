# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.644 [0.608, 0.676] | 0.269 [0.154, 0.385] | 0.688 [0.652, 0.723] | 0.091 [0.053, 0.123] | 0.136 [0.078, 0.185] |
| CNN + CBAM, mean pool | 0.484 [0.436, 0.532] | 0.423 [0.308, 0.538] | 0.491 [0.442, 0.540] | 0.088 [0.066, 0.112] | 0.146 [0.108, 0.184] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 7 | 19 | 70 | 154 |
| CNN + CBAM, mean pool | 11 | 15 | 114 | 110 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.472 [0.424, 0.516] | 0.434 [0.376, 0.491] | 0.558 [0.481, 0.636] | 0.688 [0.641, 0.731] | 0.532 [0.478, 0.582] |
| CNN + CBAM, mean pool | 0.480 [0.436, 0.520] | 0.445 [0.393, 0.497] | 0.558 [0.481, 0.623] | 0.694 [0.648, 0.735] | 0.542 [0.491, 0.590] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 75 | 98 | 34 | 43 |
| CNN + CBAM, mean pool | 77 | 96 | 34 | 43 |
