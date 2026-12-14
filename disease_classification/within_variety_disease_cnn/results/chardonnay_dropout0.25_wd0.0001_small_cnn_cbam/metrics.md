# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.580 [0.552, 0.608] | 0.574 [0.533, 0.615] | 0.586 [0.547, 0.625] | 0.569 [0.540, 0.597] | 0.571 [0.540, 0.600] |
| CNN + CBAM, mean pool | 0.552 [0.524, 0.580] | 0.590 [0.549, 0.623] | 0.516 [0.477, 0.555] | 0.537 [0.511, 0.565] | 0.562 [0.533, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70 | 52 | 53 | 75 |
| CNN + CBAM, mean pool | 72 | 50 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.540 [0.488, 0.592] | 0.466 [0.375, 0.557] | 0.580 [0.518, 0.642] | 0.376 [0.317, 0.434] | 0.416 [0.346, 0.479] |
| CNN + CBAM, mean pool | 0.632 [0.580, 0.680] | 0.443 [0.352, 0.534] | 0.735 [0.673, 0.796] | 0.476 [0.400, 0.553] | 0.459 [0.380, 0.532] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41 | 47 | 68 | 94 |
| CNN + CBAM, mean pool | 39 | 49 | 43 | 119 |
