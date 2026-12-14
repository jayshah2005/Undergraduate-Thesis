# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.448 [0.416, 0.480] | 0.385 [0.308, 0.462] | 0.455 [0.424, 0.491] | 0.076 [0.058, 0.092] | 0.127 [0.098, 0.153] |
| CNN, mean pool | 0.428 [0.404, 0.452] | 0.423 [0.346, 0.462] | 0.429 [0.406, 0.455] | 0.079 [0.065, 0.088] | 0.133 [0.109, 0.148] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 122 | 102 |
| CNN, mean pool | 11 | 15 | 128 | 96 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.480 [0.436, 0.528] | 0.422 [0.370, 0.474] | 0.610 [0.519, 0.701] | 0.709 [0.653, 0.765] | 0.529 [0.477, 0.582] |
| CNN, mean pool | 0.464 [0.416, 0.512] | 0.399 [0.347, 0.451] | 0.610 [0.519, 0.701] | 0.697 [0.640, 0.756] | 0.507 [0.455, 0.559] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 73 | 100 | 30 | 47 |
| CNN, mean pool | 69 | 104 | 30 | 47 |
