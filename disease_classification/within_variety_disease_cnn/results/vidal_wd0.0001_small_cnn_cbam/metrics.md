# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.496 [0.448, 0.544] | 0.308 [0.192, 0.423] | 0.518 [0.469, 0.571] | 0.069 [0.043, 0.094] | 0.113 [0.070, 0.154] |
| CNN + CBAM, mean pool | 0.468 [0.428, 0.508] | 0.423 [0.346, 0.462] | 0.473 [0.429, 0.518] | 0.085 [0.069, 0.098] | 0.142 [0.115, 0.161] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 108 | 116 |
| CNN + CBAM, mean pool | 11 | 15 | 118 | 106 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.440 [0.404, 0.480] | 0.329 [0.283, 0.382] | 0.688 [0.623, 0.753] | 0.704 [0.649, 0.756] | 0.449 [0.398, 0.502] |
| CNN + CBAM, mean pool | 0.488 [0.444, 0.528] | 0.486 [0.434, 0.538] | 0.494 [0.416, 0.571] | 0.683 [0.642, 0.721] | 0.568 [0.521, 0.612] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57 | 116 | 24 | 53 |
| CNN + CBAM, mean pool | 84 | 89 | 39 | 38 |
