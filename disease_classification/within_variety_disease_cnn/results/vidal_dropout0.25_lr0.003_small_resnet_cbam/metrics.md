# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 [0.468, 0.548] | 0.500 [0.462, 0.577] | 0.509 [0.464, 0.549] | 0.106 [0.093, 0.123] | 0.174 [0.155, 0.203] |
| small ResNet + CBAM, mean pool | 0.436 [0.392, 0.484] | 0.385 [0.269, 0.500] | 0.442 [0.393, 0.491] | 0.074 [0.051, 0.099] | 0.124 [0.086, 0.166] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13 | 13 | 110 | 114 |
| small ResNet + CBAM, mean pool | 10 | 16 | 125 | 99 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 [0.448, 0.528] | 0.480 [0.434, 0.526] | 0.506 [0.442, 0.571] | 0.686 [0.648, 0.722] | 0.565 [0.521, 0.607] |
| small ResNet + CBAM, mean pool | 0.500 [0.456, 0.540] | 0.474 [0.422, 0.526] | 0.558 [0.481, 0.636] | 0.707 [0.664, 0.750] | 0.567 [0.518, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 83 | 90 | 38 | 39 |
| small ResNet + CBAM, mean pool | 82 | 91 | 34 | 43 |
