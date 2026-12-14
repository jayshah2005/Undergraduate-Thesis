# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.516 [0.488, 0.544] | 0.346 [0.231, 0.423] | 0.536 [0.504, 0.562] | 0.080 [0.057, 0.100] | 0.129 [0.091, 0.162] |
| CNN + ECA, mean pool | 0.540 [0.504, 0.576] | 0.231 [0.192, 0.308] | 0.576 [0.536, 0.612] | 0.059 [0.047, 0.081] | 0.094 [0.075, 0.128] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9 | 17 | 104 | 120 |
| CNN + ECA, mean pool | 6 | 20 | 95 | 129 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.492 [0.448, 0.532] | 0.509 [0.457, 0.555] | 0.455 [0.377, 0.532] | 0.677 [0.636, 0.713] | 0.581 [0.538, 0.620] |
| CNN + ECA, mean pool | 0.508 [0.464, 0.548] | 0.474 [0.416, 0.526] | 0.584 [0.506, 0.662] | 0.719 [0.676, 0.759] | 0.571 [0.523, 0.617] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 88 | 85 | 42 | 35 |
| CNN + ECA, mean pool | 82 | 91 | 32 | 45 |
