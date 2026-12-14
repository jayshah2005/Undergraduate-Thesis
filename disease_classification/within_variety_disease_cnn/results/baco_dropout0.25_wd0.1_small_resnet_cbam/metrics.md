# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.552 [0.516, 0.589] | 0.617 [0.570, 0.673] | 0.504 [0.454, 0.553] | 0.485 [0.453, 0.518] | 0.543 [0.508, 0.582] |
| small ResNet + CBAM, mean pool | 0.560 [0.528, 0.593] | 0.607 [0.561, 0.654] | 0.525 [0.482, 0.567] | 0.492 [0.463, 0.523] | 0.544 [0.508, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66 | 41 | 70 | 71 |
| small ResNet + CBAM, mean pool | 65 | 42 | 67 | 74 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.520 [0.476, 0.565] | 0.570 [0.511, 0.630] | 0.460 [0.398, 0.531] | 0.558 [0.519, 0.600] | 0.564 [0.519, 0.609] |
| small ResNet + CBAM, mean pool | 0.460 [0.415, 0.508] | 0.237 [0.178, 0.296] | 0.726 [0.655, 0.796] | 0.508 [0.418, 0.603] | 0.323 [0.250, 0.394] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77 | 58 | 61 | 52 |
| small ResNet + CBAM, mean pool | 32 | 103 | 31 | 82 |
