# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.487 ± 0.074 | 0.488 ± 0.181 | 0.487 ± 0.231 | 0.444 ± 0.099 | 0.438 ± 0.082 |
| small ResNet + ECA, mean pool | 0.481 ± 0.059 | 0.505 ± 0.231 | 0.464 ± 0.154 | 0.399 ± 0.092 | 0.436 ± 0.152 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52.2 | 54.8 | 72.4 | 68.6 |
| small ResNet + ECA, mean pool | 54.0 | 53.0 | 75.6 | 65.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 ± 0.027 | 0.493 ± 0.107 | 0.579 ± 0.093 | 0.584 ± 0.021 | 0.530 ± 0.064 |
| small ResNet + ECA, mean pool | 0.519 ± 0.022 | 0.483 ± 0.143 | 0.563 ± 0.129 | 0.568 ± 0.013 | 0.514 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66.6 | 68.4 | 47.6 | 65.4 |
| small ResNet + ECA, mean pool | 65.2 | 69.8 | 49.4 | 63.6 |
