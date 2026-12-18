# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.584 ± 0.158 | 0.300 ± 0.171 | 0.617 ± 0.196 | 0.081 ± 0.014 | 0.124 ± 0.028 |
| small ResNet, mean pool | 0.522 ± 0.160 | 0.362 ± 0.167 | 0.540 ± 0.198 | 0.083 ± 0.010 | 0.132 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7.8 | 18.2 | 85.8 | 138.2 |
| small ResNet, mean pool | 9.4 | 16.6 | 103.0 | 121.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.475 ± 0.009 | 0.427 ± 0.035 | 0.584 ± 0.076 | 0.699 ± 0.023 | 0.529 ± 0.022 |
| small ResNet, mean pool | 0.453 ± 0.014 | 0.399 ± 0.025 | 0.574 ± 0.080 | 0.680 ± 0.028 | 0.502 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.8 | 99.2 | 32.0 | 45.0 |
| small ResNet, mean pool | 69.0 | 104.0 | 32.8 | 44.2 |
