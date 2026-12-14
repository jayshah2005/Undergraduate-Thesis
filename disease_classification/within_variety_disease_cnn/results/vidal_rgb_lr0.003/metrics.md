# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.444 [0.412, 0.476] | 0.385 [0.308, 0.462] | 0.451 [0.420, 0.487] | 0.075 [0.058, 0.090] | 0.126 [0.097, 0.151] |
| CNN, mean pool | 0.420 [0.400, 0.444] | 0.423 [0.346, 0.462] | 0.420 [0.397, 0.446] | 0.078 [0.064, 0.087] | 0.132 [0.108, 0.146] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 123 | 101 |
| CNN, mean pool | 11 | 15 | 130 | 94 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.432, 0.520] | 0.428 [0.376, 0.480] | 0.584 [0.494, 0.675] | 0.698 [0.648, 0.750] | 0.530 [0.480, 0.580] |
| CNN, mean pool | 0.464 [0.416, 0.512] | 0.405 [0.353, 0.457] | 0.597 [0.506, 0.688] | 0.693 [0.636, 0.752] | 0.511 [0.456, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 74 | 99 | 32 | 45 |
| CNN, mean pool | 70 | 103 | 31 | 46 |
