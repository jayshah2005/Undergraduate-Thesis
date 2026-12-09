# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.440 [0.396, 0.480] | 0.346 [0.231, 0.462] | 0.451 [0.406, 0.496] | 0.068 [0.047, 0.091] | 0.114 [0.077, 0.152] |
| CNN, mean pool | 0.480 [0.440, 0.520] | 0.423 [0.308, 0.538] | 0.487 [0.442, 0.531] | 0.087 [0.064, 0.110] | 0.145 [0.106, 0.182] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9 | 17 | 123 | 101 |
| CNN, mean pool | 11 | 15 | 115 | 109 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.452, 0.532] | 0.491 [0.439, 0.543] | 0.494 [0.429, 0.558] | 0.685 [0.648, 0.721] | 0.572 [0.527, 0.615] |
| CNN, mean pool | 0.480 [0.440, 0.520] | 0.457 [0.410, 0.503] | 0.532 [0.455, 0.610] | 0.687 [0.646, 0.730] | 0.549 [0.505, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 85 | 88 | 39 | 38 |
| CNN, mean pool | 79 | 94 | 36 | 41 |
