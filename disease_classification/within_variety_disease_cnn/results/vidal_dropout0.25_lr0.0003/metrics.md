# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.376 [0.332, 0.416] | 0.385 [0.231, 0.538] | 0.375 [0.330, 0.420] | 0.067 [0.041, 0.090] | 0.114 [0.070, 0.153] |
| CNN, mean pool | 0.460 [0.424, 0.496] | 0.423 [0.346, 0.462] | 0.464 [0.424, 0.504] | 0.084 [0.067, 0.096] | 0.140 [0.112, 0.159] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 140 | 84 |
| CNN, mean pool | 11 | 15 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.472 [0.432, 0.512] | 0.457 [0.405, 0.503] | 0.506 [0.429, 0.584] | 0.675 [0.632, 0.717] | 0.545 [0.498, 0.587] |
| CNN, mean pool | 0.476 [0.440, 0.512] | 0.445 [0.405, 0.486] | 0.545 [0.481, 0.610] | 0.688 [0.649, 0.728] | 0.540 [0.502, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 79 | 94 | 38 | 39 |
| CNN, mean pool | 77 | 96 | 35 | 42 |
