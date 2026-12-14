# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.436 [0.392, 0.484] | 0.500 [0.385, 0.615] | 0.429 [0.379, 0.482] | 0.092 [0.068, 0.115] | 0.156 [0.116, 0.193] |
| CNN + ECA, mean pool | 0.704 [0.656, 0.748] | 0.346 [0.231, 0.462] | 0.746 [0.692, 0.795] | 0.136 [0.094, 0.180] | 0.196 [0.136, 0.253] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 13 | 13 | 128 | 96 |
| CNN + ECA, mean pool | 9 | 17 | 57 | 167 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.472 [0.436, 0.508] | 0.474 [0.434, 0.520] | 0.468 [0.390, 0.532] | 0.667 [0.630, 0.702] | 0.554 [0.515, 0.592] |
| CNN + ECA, mean pool | 0.488 [0.444, 0.532] | 0.462 [0.410, 0.514] | 0.545 [0.467, 0.623] | 0.696 [0.650, 0.739] | 0.556 [0.509, 0.599] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 82 | 91 | 41 | 36 |
| CNN + ECA, mean pool | 80 | 93 | 35 | 42 |
