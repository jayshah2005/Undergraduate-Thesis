# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.597 [0.573, 0.621] | 0.692 [0.664, 0.720] | 0.525 [0.496, 0.560] | 0.525 [0.504, 0.547] | 0.597 [0.575, 0.617] |
| CNN + CBAM, mean pool | 0.581 [0.560, 0.601] | 0.514 [0.477, 0.551] | 0.631 [0.610, 0.645] | 0.514 [0.491, 0.536] | 0.514 [0.488, 0.544] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74 | 33 | 67 | 74 |
| CNN + CBAM, mean pool | 55 | 52 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 [0.468, 0.556] | 0.511 [0.459, 0.570] | 0.513 [0.442, 0.584] | 0.556 [0.512, 0.602] | 0.533 [0.486, 0.579] |
| CNN + CBAM, mean pool | 0.504 [0.464, 0.544] | 0.570 [0.519, 0.630] | 0.425 [0.372, 0.478] | 0.542 [0.507, 0.575] | 0.556 [0.514, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 69 | 66 | 55 | 58 |
| CNN + CBAM, mean pool | 77 | 58 | 65 | 48 |
