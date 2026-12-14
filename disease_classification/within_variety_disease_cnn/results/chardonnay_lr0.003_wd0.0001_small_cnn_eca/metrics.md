# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.560 [0.532, 0.592] | 0.598 [0.566, 0.631] | 0.523 [0.477, 0.570] | 0.545 [0.517, 0.575] | 0.570 [0.543, 0.596] |
| CNN + ECA, mean pool | 0.560 [0.528, 0.592] | 0.582 [0.541, 0.615] | 0.539 [0.484, 0.586] | 0.546 [0.515, 0.579] | 0.563 [0.531, 0.592] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73 | 49 | 61 | 67 |
| CNN + ECA, mean pool | 71 | 51 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 [0.608, 0.704] | 0.489 [0.398, 0.580] | 0.747 [0.691, 0.802] | 0.512 [0.442, 0.583] | 0.500 [0.422, 0.570] |
| CNN + ECA, mean pool | 0.552 [0.504, 0.600] | 0.466 [0.386, 0.545] | 0.599 [0.537, 0.660] | 0.387 [0.330, 0.440] | 0.423 [0.357, 0.484] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43 | 45 | 41 | 121 |
| CNN + ECA, mean pool | 41 | 47 | 65 | 97 |
