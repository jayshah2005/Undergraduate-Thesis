# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.556 [0.536, 0.577] | 0.411 [0.364, 0.449] | 0.667 [0.645, 0.688] | 0.484 [0.455, 0.511] | 0.444 [0.406, 0.475] |
| CNN, mean pool | 0.536 [0.504, 0.569] | 0.336 [0.280, 0.402] | 0.688 [0.652, 0.723] | 0.450 [0.398, 0.500] | 0.385 [0.332, 0.442] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44 | 63 | 47 | 94 |
| CNN, mean pool | 36 | 71 | 44 | 97 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.504 [0.464, 0.544] | 0.348 [0.296, 0.400] | 0.690 [0.628, 0.752] | 0.573 [0.514, 0.640] | 0.433 [0.379, 0.489] |
| CNN, mean pool | 0.508 [0.464, 0.552] | 0.348 [0.289, 0.407] | 0.699 [0.628, 0.770] | 0.580 [0.512, 0.653] | 0.435 [0.373, 0.496] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47 | 88 | 35 | 78 |
| CNN, mean pool | 47 | 88 | 34 | 79 |
