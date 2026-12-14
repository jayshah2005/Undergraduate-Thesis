# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.500, 0.572] | 0.500 [0.443, 0.557] | 0.570 [0.523, 0.617] | 0.526 [0.487, 0.566] | 0.513 [0.467, 0.558] |
| CNN + CBAM, mean pool | 0.552 [0.524, 0.584] | 0.590 [0.549, 0.631] | 0.516 [0.477, 0.562] | 0.537 [0.510, 0.566] | 0.562 [0.531, 0.594] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61 | 61 | 55 | 73 |
| CNN + CBAM, mean pool | 72 | 50 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.636 [0.584, 0.684] | 0.489 [0.398, 0.580] | 0.716 [0.654, 0.778] | 0.483 [0.414, 0.557] | 0.486 [0.413, 0.552] |
| CNN + CBAM, mean pool | 0.500 [0.456, 0.544] | 0.602 [0.534, 0.670] | 0.444 [0.389, 0.500] | 0.371 [0.336, 0.407] | 0.459 [0.414, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 43 | 45 | 46 | 116 |
| CNN + CBAM, mean pool | 53 | 35 | 90 | 72 |
