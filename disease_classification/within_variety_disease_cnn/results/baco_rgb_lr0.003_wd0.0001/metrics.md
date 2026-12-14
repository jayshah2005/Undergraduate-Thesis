# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.524, 0.585] | 0.393 [0.336, 0.449] | 0.674 [0.638, 0.709] | 0.477 [0.435, 0.522] | 0.431 [0.383, 0.478] |
| CNN, mean pool | 0.532 [0.500, 0.565] | 0.636 [0.589, 0.673] | 0.454 [0.411, 0.496] | 0.469 [0.442, 0.497] | 0.540 [0.508, 0.570] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42 | 65 | 46 | 95 |
| CNN, mean pool | 68 | 39 | 77 | 64 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.452, 0.540] | 0.281 [0.230, 0.341] | 0.752 [0.681, 0.823] | 0.576 [0.492, 0.662] | 0.378 [0.314, 0.441] |
| CNN, mean pool | 0.512 [0.468, 0.560] | 0.385 [0.326, 0.444] | 0.664 [0.593, 0.726] | 0.578 [0.519, 0.643] | 0.462 [0.407, 0.519] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 97 | 28 | 85 |
| CNN, mean pool | 52 | 83 | 38 | 75 |
