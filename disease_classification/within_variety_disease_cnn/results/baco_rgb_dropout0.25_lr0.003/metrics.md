# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 ± 0.094 | 0.477 ± 0.103 | 0.539 ± 0.148 | 0.447 ± 0.082 | 0.457 ± 0.080 |
| CNN, mean pool | 0.472 ± 0.084 | 0.486 ± 0.079 | 0.461 ± 0.184 | 0.416 ± 0.068 | 0.443 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 51.0 | 56.0 | 65.0 | 76.0 |
| CNN, mean pool | 52.0 | 55.0 | 76.0 | 65.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.516 ± 0.019 | 0.399 ± 0.095 | 0.657 ± 0.087 | 0.581 ± 0.022 | 0.468 ± 0.064 |
| CNN, mean pool | 0.507 ± 0.030 | 0.410 ± 0.129 | 0.623 ± 0.105 | 0.564 ± 0.027 | 0.467 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53.8 | 81.2 | 38.8 | 74.2 |
| CNN, mean pool | 55.4 | 79.6 | 42.6 | 70.4 |
