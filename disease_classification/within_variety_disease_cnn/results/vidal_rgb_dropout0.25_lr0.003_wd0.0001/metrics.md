# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.440, 0.512] | 0.269 [0.192, 0.385] | 0.500 [0.460, 0.536] | 0.059 [0.042, 0.082] | 0.097 [0.068, 0.135] |
| CNN, mean pool | 0.448 [0.420, 0.476] | 0.423 [0.385, 0.462] | 0.451 [0.420, 0.482] | 0.082 [0.073, 0.092] | 0.138 [0.123, 0.154] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7 | 19 | 112 | 112 |
| CNN, mean pool | 11 | 15 | 123 | 101 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 [0.476, 0.572] | 0.503 [0.439, 0.566] | 0.571 [0.494, 0.649] | 0.725 [0.679, 0.770] | 0.594 [0.540, 0.647] |
| CNN, mean pool | 0.460 [0.416, 0.504] | 0.387 [0.335, 0.439] | 0.623 [0.532, 0.714] | 0.698 [0.641, 0.756] | 0.498 [0.445, 0.547] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 87 | 86 | 33 | 44 |
| CNN, mean pool | 67 | 106 | 29 | 48 |
