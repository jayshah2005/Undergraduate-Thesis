# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.653 ± 0.015 | 0.623 ± 0.056 | 0.707 ± 0.066 | 0.791 ± 0.024 | 0.695 ± 0.027 |
| CNN, mean pool | 0.648 ± 0.016 | 0.598 ± 0.060 | 0.737 ± 0.063 | 0.803 ± 0.022 | 0.683 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 396.6 | 240.4 | 105.8 | 255.2 |
| CNN, mean pool | 381.0 | 256.0 | 95.0 | 266.0 |
