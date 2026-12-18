# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.553 ± 0.024 | 0.416 ± 0.071 | 0.683 ± 0.092 | 0.561 ± 0.037 | 0.474 ± 0.042 |
| small ResNet + CBAM, mean pool | 0.532 ± 0.012 | 0.426 ± 0.131 | 0.633 ± 0.122 | 0.527 ± 0.019 | 0.462 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 50.8 | 71.2 | 40.6 | 87.4 |
| small ResNet + CBAM, mean pool | 52.0 | 70.0 | 47.0 | 81.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.634 ± 0.020 | 0.341 ± 0.060 | 0.793 ± 0.048 | 0.474 ± 0.036 | 0.394 ± 0.041 |
| small ResNet + CBAM, mean pool | 0.570 ± 0.047 | 0.434 ± 0.104 | 0.644 ± 0.083 | 0.399 ± 0.057 | 0.413 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 30.0 | 58.0 | 33.6 | 128.4 |
| small ResNet + CBAM, mean pool | 38.2 | 49.8 | 57.6 | 104.4 |
