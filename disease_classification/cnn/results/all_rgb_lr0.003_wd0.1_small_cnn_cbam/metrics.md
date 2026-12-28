# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.648 ± 0.019 | 0.607 ± 0.047 | 0.720 ± 0.035 | 0.793 ± 0.011 | 0.687 ± 0.028 |
| CNN + CBAM, mean pool | 0.639 ± 0.018 | 0.576 ± 0.028 | 0.750 ± 0.026 | 0.803 ± 0.017 | 0.670 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 386.4 | 250.6 | 101.0 | 260.0 |
| CNN + CBAM, mean pool | 366.8 | 270.2 | 90.2 | 270.8 |
