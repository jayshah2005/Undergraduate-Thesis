# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.524 [0.492, 0.556] | 0.590 [0.549, 0.623] | 0.461 [0.414, 0.508] | 0.511 [0.483, 0.539] | 0.548 [0.519, 0.575] |
| CNN + CBAM, mean pool | 0.556 [0.528, 0.584] | 0.574 [0.541, 0.607] | 0.539 [0.492, 0.586] | 0.543 [0.515, 0.574] | 0.558 [0.530, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 72 | 50 | 69 | 59 |
| CNN + CBAM, mean pool | 70 | 52 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.632 [0.584, 0.676] | 0.455 [0.364, 0.545] | 0.728 [0.679, 0.778] | 0.476 [0.407, 0.541] | 0.465 [0.388, 0.536] |
| CNN + CBAM, mean pool | 0.652 [0.604, 0.696] | 0.489 [0.398, 0.580] | 0.741 [0.685, 0.796] | 0.506 [0.432, 0.573] | 0.497 [0.419, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40 | 48 | 44 | 118 |
| CNN + CBAM, mean pool | 43 | 45 | 42 | 120 |
