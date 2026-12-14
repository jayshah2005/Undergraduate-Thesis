# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.528 [0.484, 0.573] | 0.626 [0.570, 0.682] | 0.454 [0.397, 0.518] | 0.465 [0.430, 0.503] | 0.534 [0.492, 0.576] |
| small ResNet + CBAM, mean pool | 0.500 [0.464, 0.540] | 0.626 [0.570, 0.682] | 0.404 [0.355, 0.454] | 0.444 [0.413, 0.477] | 0.519 [0.482, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 40 | 77 | 64 |
| small ResNet + CBAM, mean pool | 67 | 40 | 84 | 57 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.480 [0.440, 0.524] | 0.341 [0.289, 0.400] | 0.646 [0.584, 0.708] | 0.535 [0.477, 0.600] | 0.416 [0.360, 0.471] |
| small ResNet + CBAM, mean pool | 0.512 [0.464, 0.560] | 0.319 [0.259, 0.378] | 0.743 [0.673, 0.814] | 0.597 [0.515, 0.685] | 0.415 [0.347, 0.478] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 46 | 89 | 40 | 73 |
| small ResNet + CBAM, mean pool | 43 | 92 | 29 | 84 |
