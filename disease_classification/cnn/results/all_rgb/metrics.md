# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.570 [0.549, 0.590] | 0.757 [0.714, 0.796] | 0.473 [0.450, 0.497] | 0.426 [0.409, 0.443] | 0.545 [0.521, 0.568] |
| CNN, mean pool | 0.566 [0.544, 0.587] | 0.737 [0.694, 0.780] | 0.477 [0.456, 0.499] | 0.422 [0.403, 0.439] | 0.536 [0.510, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 193 | 62 | 260 | 233 |
| CNN, mean pool | 188 | 67 | 258 | 235 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.654 [0.635, 0.673] | 0.615 [0.590, 0.641] | 0.723 [0.695, 0.751] | 0.797 [0.780, 0.815] | 0.694 [0.674, 0.714] |
| CNN, mean pool | 0.649 [0.629, 0.667] | 0.593 [0.568, 0.619] | 0.748 [0.723, 0.776] | 0.806 [0.788, 0.824] | 0.684 [0.662, 0.703] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 392 | 245 | 100 | 261 |
| CNN, mean pool | 378 | 259 | 91 | 270 |
