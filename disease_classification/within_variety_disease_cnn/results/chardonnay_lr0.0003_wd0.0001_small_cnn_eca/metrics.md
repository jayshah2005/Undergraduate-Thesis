# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.588 [0.564, 0.616] | 0.631 [0.607, 0.648] | 0.547 [0.500, 0.594] | 0.570 [0.546, 0.598] | 0.599 [0.579, 0.619] |
| CNN + ECA, mean pool | 0.560 [0.528, 0.592] | 0.590 [0.549, 0.623] | 0.531 [0.484, 0.578] | 0.545 [0.515, 0.576] | 0.567 [0.536, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 77 | 45 | 58 | 70 |
| CNN + ECA, mean pool | 72 | 50 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.616 [0.568, 0.668] | 0.386 [0.295, 0.477] | 0.741 [0.679, 0.802] | 0.447 [0.366, 0.532] | 0.415 [0.329, 0.491] |
| CNN + ECA, mean pool | 0.552 [0.508, 0.592] | 0.455 [0.364, 0.545] | 0.605 [0.562, 0.648] | 0.385 [0.327, 0.435] | 0.417 [0.346, 0.477] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 34 | 54 | 42 | 120 |
| CNN + ECA, mean pool | 40 | 48 | 64 | 98 |
