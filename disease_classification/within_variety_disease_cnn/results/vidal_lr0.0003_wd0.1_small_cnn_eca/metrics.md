# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.512 [0.476, 0.548] | 0.231 [0.115, 0.346] | 0.545 [0.509, 0.585] | 0.056 [0.029, 0.083] | 0.090 [0.047, 0.133] |
| CNN + ECA, mean pool | 0.508 [0.460, 0.556] | 0.346 [0.231, 0.500] | 0.527 [0.473, 0.580] | 0.078 [0.053, 0.108] | 0.128 [0.086, 0.177] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6 | 20 | 102 | 122 |
| CNN + ECA, mean pool | 9 | 17 | 106 | 118 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.476 [0.436, 0.516] | 0.434 [0.393, 0.480] | 0.571 [0.494, 0.649] | 0.694 [0.651, 0.741] | 0.534 [0.493, 0.576] |
| CNN + ECA, mean pool | 0.516 [0.472, 0.560] | 0.503 [0.451, 0.555] | 0.545 [0.481, 0.610] | 0.713 [0.675, 0.752] | 0.590 [0.542, 0.634] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 75 | 98 | 33 | 44 |
| CNN + ECA, mean pool | 87 | 86 | 35 | 42 |
