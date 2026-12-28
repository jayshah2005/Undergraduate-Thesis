# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.653 ± 0.013 | 0.599 ± 0.025 | 0.747 ± 0.016 | 0.807 ± 0.008 | 0.688 ± 0.017 |
| CNN + ECA, mean pool | 0.649 ± 0.012 | 0.592 ± 0.015 | 0.748 ± 0.013 | 0.806 ± 0.011 | 0.683 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 381.8 | 255.2 | 91.2 | 269.8 |
| CNN + ECA, mean pool | 377.4 | 259.6 | 91.0 | 270.0 |
