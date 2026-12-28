# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.631 ± 0.035 | 0.812 ± 0.043 | 0.569 ± 0.043 | 0.395 ± 0.030 | 0.531 ± 0.032 |
| CNN + CBAM, mean pool | 0.643 ± 0.026 | 0.758 ± 0.075 | 0.604 ± 0.054 | 0.399 ± 0.016 | 0.521 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 208.0 | 48.0 | 320.0 | 422.0 |
| CNN + CBAM, mean pool | 194.0 | 62.0 | 293.8 | 448.2 |
