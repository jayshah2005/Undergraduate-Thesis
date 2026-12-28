# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.643 ± 0.033 | 0.569 ± 0.063 | 0.774 ± 0.027 | 0.816 ± 0.011 | 0.669 ± 0.047 |
| small ResNet + ECA, mean pool | 0.649 ± 0.019 | 0.582 ± 0.032 | 0.768 ± 0.007 | 0.815 ± 0.007 | 0.679 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 362.6 | 274.4 | 81.6 | 279.4 |
| small ResNet + ECA, mean pool | 370.8 | 266.2 | 83.8 | 277.2 |
