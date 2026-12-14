# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.564 [0.536, 0.592] | 0.615 [0.582, 0.648] | 0.516 [0.469, 0.562] | 0.547 [0.521, 0.576] | 0.579 [0.553, 0.605] |
| CNN + ECA, mean pool | 0.540 [0.520, 0.560] | 0.631 [0.607, 0.648] | 0.453 [0.422, 0.484] | 0.524 [0.507, 0.542] | 0.572 [0.554, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 75 | 47 | 62 | 66 |
| CNN + ECA, mean pool | 77 | 45 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.608 [0.556, 0.660] | 0.455 [0.364, 0.534] | 0.691 [0.630, 0.753] | 0.444 [0.375, 0.517] | 0.449 [0.375, 0.517] |
| CNN + ECA, mean pool | 0.532 [0.480, 0.580] | 0.477 [0.398, 0.557] | 0.562 [0.500, 0.630] | 0.372 [0.319, 0.425] | 0.418 [0.354, 0.478] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40 | 48 | 50 | 112 |
| CNN + ECA, mean pool | 42 | 46 | 71 | 91 |
