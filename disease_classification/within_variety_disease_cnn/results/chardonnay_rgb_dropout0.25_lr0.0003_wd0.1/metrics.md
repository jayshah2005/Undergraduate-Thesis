# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.572 [0.532, 0.608] | 0.426 [0.369, 0.484] | 0.711 [0.656, 0.758] | 0.584 [0.527, 0.637] | 0.493 [0.435, 0.546] |
| CNN, mean pool | 0.560 [0.512, 0.608] | 0.451 [0.377, 0.525] | 0.664 [0.594, 0.727] | 0.561 [0.500, 0.622] | 0.500 [0.433, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 52 | 70 | 37 | 91 |
| CNN, mean pool | 55 | 67 | 43 | 85 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.620 [0.564, 0.676] | 0.455 [0.364, 0.557] | 0.710 [0.642, 0.778] | 0.460 [0.380, 0.539] | 0.457 [0.375, 0.537] |
| CNN, mean pool | 0.628 [0.568, 0.684] | 0.511 [0.420, 0.602] | 0.691 [0.617, 0.759] | 0.474 [0.400, 0.548] | 0.492 [0.414, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 47 | 115 |
| CNN, mean pool | 45 | 43 | 50 | 112 |
