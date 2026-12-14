# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.589 [0.560, 0.621] | 0.449 [0.411, 0.486] | 0.695 [0.652, 0.738] | 0.527 [0.489, 0.573] | 0.485 [0.447, 0.519] |
| CNN + CBAM, mean pool | 0.552 [0.524, 0.581] | 0.505 [0.477, 0.542] | 0.589 [0.546, 0.624] | 0.482 [0.454, 0.513] | 0.493 [0.466, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 59 | 43 | 98 |
| CNN + CBAM, mean pool | 54 | 53 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.448 [0.399, 0.496] | 0.311 [0.244, 0.378] | 0.611 [0.540, 0.681] | 0.488 [0.419, 0.560] | 0.380 [0.311, 0.450] |
| CNN + CBAM, mean pool | 0.504 [0.460, 0.548] | 0.533 [0.474, 0.593] | 0.469 [0.407, 0.540] | 0.545 [0.504, 0.588] | 0.539 [0.492, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 42 | 93 | 44 | 69 |
| CNN + CBAM, mean pool | 72 | 63 | 60 | 53 |
