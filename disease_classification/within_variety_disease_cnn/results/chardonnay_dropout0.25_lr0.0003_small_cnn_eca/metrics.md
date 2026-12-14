# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.560 [0.536, 0.584] | 0.639 [0.623, 0.648] | 0.484 [0.445, 0.531] | 0.542 [0.521, 0.564] | 0.586 [0.570, 0.601] |
| CNN + ECA, mean pool | 0.552 [0.528, 0.576] | 0.623 [0.598, 0.648] | 0.484 [0.445, 0.531] | 0.535 [0.514, 0.559] | 0.576 [0.554, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 44 | 66 | 62 |
| CNN + ECA, mean pool | 76 | 46 | 66 | 62 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.596 [0.548, 0.640] | 0.330 [0.250, 0.409] | 0.741 [0.685, 0.796] | 0.408 [0.325, 0.487] | 0.365 [0.282, 0.440] |
| CNN + ECA, mean pool | 0.456 [0.412, 0.500] | 0.455 [0.364, 0.534] | 0.457 [0.407, 0.512] | 0.312 [0.264, 0.355] | 0.370 [0.306, 0.425] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 29 | 59 | 42 | 120 |
| CNN + ECA, mean pool | 40 | 48 | 88 | 74 |
