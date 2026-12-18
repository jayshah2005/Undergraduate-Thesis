# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.556 ± 0.016 | 0.470 ± 0.053 | 0.637 ± 0.045 | 0.553 ± 0.019 | 0.507 ± 0.033 |
| small ResNet + ECA, mean pool | 0.547 ± 0.016 | 0.462 ± 0.067 | 0.628 ± 0.067 | 0.543 ± 0.021 | 0.497 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.4 | 64.6 | 46.4 | 81.6 |
| small ResNet + ECA, mean pool | 56.4 | 65.6 | 47.6 | 80.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.616 ± 0.043 | 0.525 ± 0.082 | 0.665 ± 0.106 | 0.467 ± 0.035 | 0.489 ± 0.023 |
| small ResNet + ECA, mean pool | 0.603 ± 0.042 | 0.486 ± 0.143 | 0.667 ± 0.125 | 0.445 ± 0.033 | 0.456 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 46.2 | 41.8 | 54.2 | 107.8 |
| small ResNet + ECA, mean pool | 42.8 | 45.2 | 54.0 | 108.0 |
