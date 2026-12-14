# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.372 [0.336, 0.412] | 0.462 [0.346, 0.615] | 0.362 [0.321, 0.402] | 0.077 [0.056, 0.099] | 0.133 [0.096, 0.170] |
| CNN + CBAM, mean pool | 0.636 [0.600, 0.672] | 0.192 [0.192, 0.192] | 0.688 [0.647, 0.728] | 0.067 [0.060, 0.076] | 0.099 [0.091, 0.109] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12 | 14 | 143 | 81 |
| CNN + CBAM, mean pool | 5 | 21 | 70 | 154 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 [0.432, 0.524] | 0.480 [0.422, 0.538] | 0.481 [0.390, 0.558] | 0.675 [0.630, 0.716] | 0.561 [0.509, 0.609] |
| CNN + CBAM, mean pool | 0.468 [0.432, 0.504] | 0.428 [0.382, 0.474] | 0.558 [0.506, 0.610] | 0.685 [0.650, 0.721] | 0.527 [0.481, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 83 | 90 | 40 | 37 |
| CNN + CBAM, mean pool | 74 | 99 | 34 | 43 |
