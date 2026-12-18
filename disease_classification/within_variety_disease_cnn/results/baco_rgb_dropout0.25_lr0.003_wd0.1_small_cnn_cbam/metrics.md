# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.537 ± 0.038 | 0.568 ± 0.201 | 0.513 ± 0.121 | 0.460 ± 0.050 | 0.500 ± 0.120 |
| CNN + CBAM, mean pool | 0.507 ± 0.060 | 0.492 ± 0.250 | 0.519 ± 0.226 | 0.427 ± 0.062 | 0.434 ± 0.158 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60.8 | 46.2 | 68.6 | 72.4 |
| CNN + CBAM, mean pool | 52.6 | 54.4 | 67.8 | 73.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.499 ± 0.017 | 0.393 ± 0.079 | 0.627 ± 0.087 | 0.558 ± 0.024 | 0.457 ± 0.055 |
| CNN + CBAM, mean pool | 0.498 ± 0.018 | 0.301 ± 0.082 | 0.733 ± 0.073 | 0.572 ± 0.024 | 0.389 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.0 | 82.0 | 42.2 | 70.8 |
| CNN + CBAM, mean pool | 40.6 | 94.4 | 30.2 | 82.8 |
