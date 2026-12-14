# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 [0.556, 0.613] | 0.636 [0.589, 0.682] | 0.546 [0.518, 0.575] | 0.515 [0.489, 0.542] | 0.569 [0.536, 0.602] |
| CNN + CBAM, mean pool | 0.573 [0.556, 0.589] | 0.495 [0.467, 0.533] | 0.631 [0.610, 0.645] | 0.505 [0.486, 0.524] | 0.500 [0.478, 0.526] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68 | 39 | 64 | 77 |
| CNN + CBAM, mean pool | 53 | 54 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 [0.440, 0.528] | 0.326 [0.259, 0.393] | 0.673 [0.611, 0.735] | 0.543 [0.473, 0.608] | 0.407 [0.340, 0.473] |
| CNN + CBAM, mean pool | 0.516 [0.472, 0.565] | 0.496 [0.437, 0.563] | 0.540 [0.469, 0.611] | 0.563 [0.515, 0.613] | 0.528 [0.474, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44 | 91 | 37 | 76 |
| CNN + CBAM, mean pool | 67 | 68 | 52 | 61 |
