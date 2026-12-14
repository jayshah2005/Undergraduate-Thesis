# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.568 [0.532, 0.604] | 0.590 [0.549, 0.631] | 0.547 [0.492, 0.602] | 0.554 [0.519, 0.589] | 0.571 [0.539, 0.605] |
| CNN + ECA, mean pool | 0.568 [0.536, 0.596] | 0.598 [0.566, 0.631] | 0.539 [0.484, 0.594] | 0.553 [0.522, 0.584] | 0.575 [0.547, 0.601] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72 | 50 | 58 | 70 |
| CNN + ECA, mean pool | 73 | 49 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.628 [0.584, 0.676] | 0.455 [0.364, 0.545] | 0.722 [0.667, 0.778] | 0.471 [0.402, 0.542] | 0.462 [0.386, 0.534] |
| CNN + ECA, mean pool | 0.648 [0.596, 0.692] | 0.466 [0.375, 0.557] | 0.747 [0.691, 0.802] | 0.500 [0.425, 0.575] | 0.482 [0.403, 0.554] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40 | 48 | 45 | 117 |
| CNN + ECA, mean pool | 41 | 47 | 41 | 121 |
