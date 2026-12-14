# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 [0.476, 0.556] | 0.280 [0.215, 0.346] | 0.695 [0.645, 0.745] | 0.411 [0.338, 0.480] | 0.333 [0.263, 0.398] |
| small ResNet, mean pool | 0.581 [0.552, 0.609] | 0.215 [0.168, 0.271] | 0.858 [0.823, 0.894] | 0.535 [0.452, 0.625] | 0.307 [0.245, 0.368] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 30 | 77 | 43 | 98 |
| small ResNet, mean pool | 23 | 84 | 20 | 121 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.577 [0.528, 0.625] | 0.585 [0.519, 0.652] | 0.566 [0.496, 0.637] | 0.617 [0.570, 0.664] | 0.601 [0.548, 0.651] |
| small ResNet, mean pool | 0.520 [0.464, 0.577] | 0.496 [0.422, 0.571] | 0.549 [0.469, 0.637] | 0.568 [0.508, 0.630] | 0.530 [0.463, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 79 | 56 | 49 | 64 |
| small ResNet, mean pool | 67 | 68 | 51 | 62 |
