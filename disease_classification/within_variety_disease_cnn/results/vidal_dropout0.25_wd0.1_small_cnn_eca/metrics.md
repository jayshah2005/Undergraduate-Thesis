# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.460 [0.416, 0.508] | 0.346 [0.231, 0.462] | 0.473 [0.424, 0.522] | 0.071 [0.048, 0.098] | 0.118 [0.079, 0.163] |
| CNN + ECA, mean pool | 0.420 [0.380, 0.464] | 0.346 [0.231, 0.462] | 0.429 [0.384, 0.473] | 0.066 [0.045, 0.088] | 0.110 [0.075, 0.147] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9 | 17 | 118 | 106 |
| CNN + ECA, mean pool | 9 | 17 | 128 | 96 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.476 [0.432, 0.516] | 0.462 [0.410, 0.509] | 0.506 [0.442, 0.571] | 0.678 [0.636, 0.715] | 0.550 [0.504, 0.591] |
| CNN + ECA, mean pool | 0.484 [0.444, 0.520] | 0.491 [0.445, 0.538] | 0.468 [0.390, 0.532] | 0.675 [0.638, 0.709] | 0.569 [0.527, 0.607] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 80 | 93 | 38 | 39 |
| CNN + ECA, mean pool | 85 | 88 | 41 | 36 |
