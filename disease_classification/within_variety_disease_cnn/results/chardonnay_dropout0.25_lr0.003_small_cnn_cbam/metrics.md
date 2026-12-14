# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.568 [0.548, 0.588] | 0.500 [0.475, 0.525] | 0.633 [0.594, 0.664] | 0.565 [0.539, 0.589] | 0.530 [0.511, 0.553] |
| CNN + CBAM, mean pool | 0.532 [0.504, 0.560] | 0.516 [0.492, 0.549] | 0.547 [0.492, 0.594] | 0.521 [0.492, 0.551] | 0.519 [0.494, 0.546] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61 | 61 | 47 | 81 |
| CNN + CBAM, mean pool | 63 | 59 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.484, 0.584] | 0.443 [0.352, 0.534] | 0.586 [0.525, 0.648] | 0.368 [0.309, 0.427] | 0.402 [0.332, 0.468] |
| CNN + CBAM, mean pool | 0.652 [0.604, 0.696] | 0.580 [0.500, 0.659] | 0.691 [0.630, 0.747] | 0.505 [0.449, 0.561] | 0.540 [0.482, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 39 | 49 | 67 | 95 |
| CNN + CBAM, mean pool | 51 | 37 | 50 | 112 |
