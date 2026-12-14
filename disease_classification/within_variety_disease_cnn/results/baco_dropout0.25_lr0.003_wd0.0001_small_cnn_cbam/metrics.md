# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.589 [0.565, 0.613] | 0.664 [0.626, 0.701] | 0.532 [0.504, 0.560] | 0.518 [0.496, 0.541] | 0.582 [0.554, 0.609] |
| CNN + CBAM, mean pool | 0.577 [0.548, 0.605] | 0.589 [0.533, 0.645] | 0.567 [0.532, 0.603] | 0.508 [0.479, 0.537] | 0.545 [0.509, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71 | 36 | 66 | 75 |
| CNN + CBAM, mean pool | 63 | 44 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 [0.452, 0.548] | 0.356 [0.289, 0.422] | 0.673 [0.611, 0.735] | 0.565 [0.494, 0.632] | 0.436 [0.370, 0.500] |
| CNN + CBAM, mean pool | 0.516 [0.472, 0.565] | 0.504 [0.437, 0.570] | 0.531 [0.460, 0.593] | 0.562 [0.516, 0.608] | 0.531 [0.476, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 87 | 37 | 76 |
| CNN + CBAM, mean pool | 68 | 67 | 53 | 60 |
