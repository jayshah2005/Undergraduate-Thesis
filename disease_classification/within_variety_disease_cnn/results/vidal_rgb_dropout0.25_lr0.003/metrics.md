# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.436 ± 0.067 | 0.423 ± 0.072 | 0.438 ± 0.080 | 0.080 ± 0.011 | 0.135 ± 0.018 |
| CNN, mean pool | 0.422 ± 0.091 | 0.485 ± 0.117 | 0.415 ± 0.113 | 0.088 ± 0.012 | 0.148 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.0 | 15.0 | 126.0 | 98.0 |
| CNN, mean pool | 12.6 | 13.4 | 131.0 | 93.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.507 ± 0.039 | 0.479 ± 0.042 | 0.571 ± 0.059 | 0.715 ± 0.039 | 0.573 ± 0.041 |
| CNN, mean pool | 0.477 ± 0.025 | 0.402 ± 0.029 | 0.644 ± 0.063 | 0.718 ± 0.034 | 0.515 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 82.8 | 90.2 | 33.0 | 44.0 |
| CNN, mean pool | 69.6 | 103.4 | 27.4 | 49.6 |
