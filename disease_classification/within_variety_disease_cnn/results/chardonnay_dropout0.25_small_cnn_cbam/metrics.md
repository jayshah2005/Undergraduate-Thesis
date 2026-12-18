# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.550 ± 0.046 | 0.543 ± 0.031 | 0.556 ± 0.104 | 0.543 ± 0.049 | 0.541 ± 0.025 |
| CNN + CBAM, mean pool | 0.542 ± 0.025 | 0.498 ± 0.144 | 0.583 ± 0.122 | 0.532 ± 0.035 | 0.506 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66.2 | 55.8 | 56.8 | 71.2 |
| CNN + CBAM, mean pool | 60.8 | 61.2 | 53.4 | 74.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.542 ± 0.076 | 0.545 ± 0.077 | 0.541 ± 0.148 | 0.403 ± 0.057 | 0.457 ± 0.031 |
| CNN + CBAM, mean pool | 0.558 ± 0.067 | 0.443 ± 0.128 | 0.620 ± 0.163 | 0.404 ± 0.057 | 0.406 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.0 | 40.0 | 74.4 | 87.6 |
| CNN + CBAM, mean pool | 39.0 | 49.0 | 61.6 | 100.4 |
