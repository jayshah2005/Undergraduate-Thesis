# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 [0.540, 0.596] | 0.607 [0.574, 0.631] | 0.531 [0.484, 0.578] | 0.552 [0.525, 0.581] | 0.578 [0.554, 0.602] |
| CNN, mean pool | 0.552 [0.532, 0.576] | 0.631 [0.607, 0.648] | 0.477 [0.438, 0.523] | 0.535 [0.517, 0.557] | 0.579 [0.561, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 74 | 48 | 60 | 68 |
| CNN, mean pool | 77 | 45 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.628 [0.576, 0.676] | 0.489 [0.409, 0.568] | 0.704 [0.642, 0.765] | 0.473 [0.405, 0.540] | 0.480 [0.411, 0.543] |
| CNN, mean pool | 0.632 [0.584, 0.680] | 0.443 [0.352, 0.534] | 0.735 [0.679, 0.790] | 0.476 [0.403, 0.549] | 0.459 [0.380, 0.531] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 48 | 114 |
| CNN, mean pool | 39 | 49 | 43 | 119 |
