# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.624 [0.592, 0.656] | 0.192 [0.115, 0.269] | 0.674 [0.643, 0.710] | 0.064 [0.038, 0.095] | 0.096 [0.058, 0.140] |
| CNN, mean pool | 0.568 [0.540, 0.596] | 0.192 [0.192, 0.192] | 0.612 [0.580, 0.643] | 0.054 [0.051, 0.059] | 0.085 [0.080, 0.090] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 5 | 21 | 73 | 151 |
| CNN, mean pool | 5 | 21 | 87 | 137 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.432, 0.524] | 0.405 [0.353, 0.457] | 0.636 [0.545, 0.727] | 0.714 [0.657, 0.775] | 0.517 [0.466, 0.566] |
| CNN, mean pool | 0.472 [0.424, 0.520] | 0.382 [0.324, 0.439] | 0.675 [0.584, 0.766] | 0.725 [0.663, 0.793] | 0.500 [0.440, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 70 | 103 | 28 | 49 |
| CNN, mean pool | 66 | 107 | 25 | 52 |
