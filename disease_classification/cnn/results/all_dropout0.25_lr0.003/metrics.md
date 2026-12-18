# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.666 ± 0.031 | 0.657 ± 0.068 | 0.683 ± 0.039 | 0.785 ± 0.008 | 0.713 ± 0.040 |
| CNN, mean pool | 0.653 ± 0.018 | 0.605 ± 0.065 | 0.737 ± 0.068 | 0.805 ± 0.025 | 0.688 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 418.2 | 218.8 | 114.6 | 246.4 |
| CNN, mean pool | 385.2 | 251.8 | 95.0 | 266.0 |
