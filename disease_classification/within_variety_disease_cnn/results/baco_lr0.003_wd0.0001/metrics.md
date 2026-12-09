# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.536 [0.508, 0.565] | 0.514 [0.477, 0.551] | 0.553 [0.510, 0.596] | 0.466 [0.435, 0.496] | 0.489 [0.459, 0.522] |
| CNN, mean pool | 0.536 [0.496, 0.577] | 0.654 [0.598, 0.710] | 0.447 [0.390, 0.504] | 0.473 [0.441, 0.507] | 0.549 [0.512, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55 | 52 | 63 | 78 |
| CNN, mean pool | 70 | 37 | 78 | 63 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.452, 0.540] | 0.430 [0.370, 0.489] | 0.575 [0.504, 0.646] | 0.547 [0.495, 0.600] | 0.481 [0.426, 0.533] |
| CNN, mean pool | 0.488 [0.431, 0.544] | 0.481 [0.407, 0.563] | 0.496 [0.416, 0.575] | 0.533 [0.477, 0.590] | 0.506 [0.444, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 77 | 48 | 65 |
| CNN, mean pool | 65 | 70 | 57 | 56 |
