# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.524 [0.476, 0.572] | 0.308 [0.154, 0.462] | 0.549 [0.496, 0.603] | 0.073 [0.037, 0.108] | 0.119 [0.060, 0.175] |
| CNN + CBAM, mean pool | 0.544 [0.496, 0.588] | 0.308 [0.192, 0.462] | 0.571 [0.522, 0.621] | 0.077 [0.046, 0.112] | 0.123 [0.075, 0.180] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 101 | 123 |
| CNN + CBAM, mean pool | 8 | 18 | 96 | 128 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.520 [0.468, 0.568] | 0.509 [0.445, 0.572] | 0.545 [0.468, 0.623] | 0.715 [0.667, 0.759] | 0.595 [0.539, 0.645] |
| CNN + CBAM, mean pool | 0.512 [0.472, 0.552] | 0.532 [0.480, 0.584] | 0.468 [0.403, 0.532] | 0.692 [0.659, 0.723] | 0.601 [0.560, 0.641] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 88 | 85 | 35 | 42 |
| CNN + CBAM, mean pool | 92 | 81 | 41 | 36 |
