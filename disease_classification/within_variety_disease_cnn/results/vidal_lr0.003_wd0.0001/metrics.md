# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.416, 0.520] | 0.462 [0.346, 0.577] | 0.469 [0.415, 0.522] | 0.092 [0.067, 0.118] | 0.153 [0.111, 0.196] |
| CNN, mean pool | 0.348 [0.308, 0.388] | 0.462 [0.346, 0.577] | 0.335 [0.295, 0.375] | 0.075 [0.056, 0.094] | 0.128 [0.096, 0.161] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12 | 14 | 119 | 105 |
| CNN, mean pool | 12 | 14 | 149 | 75 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.488 [0.440, 0.532] | 0.457 [0.399, 0.509] | 0.558 [0.481, 0.636] | 0.699 [0.650, 0.743] | 0.552 [0.500, 0.599] |
| CNN, mean pool | 0.480 [0.436, 0.524] | 0.416 [0.358, 0.468] | 0.623 [0.545, 0.701] | 0.713 [0.663, 0.760] | 0.526 [0.470, 0.573] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 79 | 94 | 34 | 43 |
| CNN, mean pool | 72 | 101 | 29 | 48 |
