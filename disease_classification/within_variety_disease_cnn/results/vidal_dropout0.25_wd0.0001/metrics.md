# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.392 [0.356, 0.428] | 0.423 [0.346, 0.462] | 0.388 [0.353, 0.429] | 0.074 [0.063, 0.085] | 0.126 [0.106, 0.143] |
| CNN, mean pool | 0.456 [0.408, 0.500] | 0.423 [0.308, 0.538] | 0.460 [0.411, 0.509] | 0.083 [0.060, 0.108] | 0.139 [0.101, 0.181] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11 | 15 | 137 | 87 |
| CNN, mean pool | 11 | 15 | 121 | 103 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.444, 0.536] | 0.451 [0.393, 0.503] | 0.584 [0.494, 0.675] | 0.709 [0.660, 0.757] | 0.551 [0.498, 0.599] |
| CNN, mean pool | 0.496 [0.456, 0.536] | 0.491 [0.445, 0.538] | 0.506 [0.442, 0.571] | 0.691 [0.654, 0.727] | 0.574 [0.532, 0.614] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 95 | 32 | 45 |
| CNN, mean pool | 85 | 88 | 38 | 39 |
