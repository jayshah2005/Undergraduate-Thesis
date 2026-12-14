# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.620 [0.580, 0.660] | 0.269 [0.154, 0.346] | 0.661 [0.621, 0.701] | 0.084 [0.051, 0.114] | 0.128 [0.077, 0.171] |
| CNN + CBAM, mean pool | 0.460 [0.428, 0.492] | 0.423 [0.346, 0.462] | 0.464 [0.429, 0.500] | 0.084 [0.068, 0.095] | 0.140 [0.114, 0.158] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 7 | 19 | 76 | 148 |
| CNN + CBAM, mean pool | 11 | 15 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.464 [0.420, 0.508] | 0.410 [0.353, 0.468] | 0.584 [0.506, 0.662] | 0.689 [0.636, 0.737] | 0.514 [0.460, 0.565] |
| CNN + CBAM, mean pool | 0.544 [0.496, 0.592] | 0.543 [0.486, 0.601] | 0.545 [0.455, 0.623] | 0.729 [0.685, 0.773] | 0.623 [0.571, 0.671] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71 | 102 | 32 | 45 |
| CNN + CBAM, mean pool | 94 | 79 | 35 | 42 |
