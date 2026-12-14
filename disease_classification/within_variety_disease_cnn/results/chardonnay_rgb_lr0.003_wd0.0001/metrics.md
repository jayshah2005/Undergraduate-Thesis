# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.580 [0.548, 0.612] | 0.443 [0.393, 0.492] | 0.711 [0.664, 0.758] | 0.593 [0.547, 0.640] | 0.507 [0.462, 0.550] |
| CNN, mean pool | 0.544 [0.504, 0.580] | 0.557 [0.508, 0.599] | 0.531 [0.477, 0.586] | 0.531 [0.493, 0.566] | 0.544 [0.504, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54 | 68 | 37 | 91 |
| CNN, mean pool | 68 | 54 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.628 [0.576, 0.680] | 0.477 [0.386, 0.568] | 0.710 [0.648, 0.772] | 0.472 [0.402, 0.545] | 0.475 [0.400, 0.547] |
| CNN, mean pool | 0.644 [0.592, 0.696] | 0.511 [0.420, 0.602] | 0.716 [0.654, 0.778] | 0.495 [0.422, 0.570] | 0.503 [0.428, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42 | 46 | 47 | 115 |
| CNN, mean pool | 45 | 43 | 46 | 116 |
