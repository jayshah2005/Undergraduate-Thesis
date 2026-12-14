# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.512, 0.592] | 0.533 [0.475, 0.590] | 0.570 [0.516, 0.625] | 0.542 [0.500, 0.585] | 0.537 [0.494, 0.581] |
| small ResNet, mean pool | 0.580 [0.544, 0.616] | 0.475 [0.426, 0.533] | 0.680 [0.625, 0.734] | 0.586 [0.538, 0.634] | 0.525 [0.477, 0.571] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 65 | 57 | 55 | 73 |
| small ResNet, mean pool | 58 | 64 | 41 | 87 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.628 [0.580, 0.680] | 0.500 [0.420, 0.591] | 0.698 [0.636, 0.759] | 0.473 [0.409, 0.543] | 0.486 [0.419, 0.554] |
| small ResNet, mean pool | 0.620 [0.572, 0.668] | 0.614 [0.534, 0.693] | 0.623 [0.562, 0.685] | 0.470 [0.418, 0.524] | 0.532 [0.474, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44 | 44 | 49 | 113 |
| small ResNet, mean pool | 54 | 34 | 61 | 101 |
