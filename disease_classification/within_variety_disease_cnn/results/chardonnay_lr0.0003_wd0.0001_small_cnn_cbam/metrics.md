# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.572 [0.536, 0.608] | 0.541 [0.492, 0.590] | 0.602 [0.547, 0.656] | 0.564 [0.525, 0.603] | 0.552 [0.513, 0.589] |
| CNN + CBAM, mean pool | 0.532 [0.496, 0.568] | 0.566 [0.525, 0.607] | 0.500 [0.445, 0.555] | 0.519 [0.485, 0.552] | 0.541 [0.506, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66 | 56 | 51 | 77 |
| CNN + CBAM, mean pool | 69 | 53 | 64 | 64 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.576 [0.524, 0.628] | 0.545 [0.455, 0.625] | 0.593 [0.525, 0.654] | 0.421 [0.367, 0.477] | 0.475 [0.412, 0.535] |
| CNN + CBAM, mean pool | 0.600 [0.548, 0.648] | 0.489 [0.409, 0.568] | 0.660 [0.593, 0.722] | 0.439 [0.374, 0.500] | 0.462 [0.393, 0.527] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 40 | 66 | 96 |
| CNN + CBAM, mean pool | 43 | 45 | 55 | 107 |
