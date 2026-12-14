# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.580 [0.552, 0.608] | 0.566 [0.525, 0.607] | 0.594 [0.547, 0.641] | 0.570 [0.540, 0.602] | 0.568 [0.538, 0.599] |
| small ResNet + CBAM, mean pool | 0.540 [0.504, 0.572] | 0.533 [0.484, 0.574] | 0.547 [0.492, 0.594] | 0.528 [0.492, 0.564] | 0.531 [0.492, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69 | 53 | 52 | 76 |
| small ResNet + CBAM, mean pool | 65 | 57 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.592 [0.544, 0.644] | 0.466 [0.375, 0.545] | 0.660 [0.599, 0.722] | 0.427 [0.363, 0.495] | 0.446 [0.372, 0.511] |
| small ResNet + CBAM, mean pool | 0.612 [0.560, 0.664] | 0.455 [0.375, 0.545] | 0.698 [0.636, 0.759] | 0.449 [0.380, 0.522] | 0.452 [0.381, 0.523] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41 | 47 | 55 | 107 |
| small ResNet + CBAM, mean pool | 40 | 48 | 49 | 113 |
