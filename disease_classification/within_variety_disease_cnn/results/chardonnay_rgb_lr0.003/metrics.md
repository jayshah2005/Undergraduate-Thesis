# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.572 [0.544, 0.600] | 0.402 [0.352, 0.443] | 0.734 [0.703, 0.766] | 0.590 [0.549, 0.631] | 0.478 [0.434, 0.517] |
| CNN, mean pool | 0.528 [0.492, 0.564] | 0.541 [0.492, 0.590] | 0.516 [0.469, 0.562] | 0.516 [0.481, 0.550] | 0.528 [0.488, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 49 | 73 | 34 | 94 |
| CNN, mean pool | 66 | 56 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 [0.600, 0.704] | 0.455 [0.364, 0.545] | 0.759 [0.698, 0.821] | 0.506 [0.427, 0.593] | 0.479 [0.400, 0.555] |
| CNN, mean pool | 0.644 [0.588, 0.696] | 0.545 [0.455, 0.636] | 0.698 [0.630, 0.765] | 0.495 [0.426, 0.567] | 0.519 [0.444, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 39 | 123 |
| CNN, mean pool | 48 | 40 | 49 | 113 |
