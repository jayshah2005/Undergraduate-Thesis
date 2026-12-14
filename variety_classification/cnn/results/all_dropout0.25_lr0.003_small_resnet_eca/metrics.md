# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.903 [0.891, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.980 | 0.910 |
| small ResNet + ECA, mean pool | Cab Franc | 0.844 | 0.906 |
| small ResNet + ECA, mean pool | Chardonnay | 0.972 | 0.988 |
| small ResNet + ECA, mean pool | Vidal | 0.816 | 0.810 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 243 | 0 | 0 | 5 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 211 | 3 | 36 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 243 | 7 |
| small ResNet + ECA, mean pool | Vidal | 24 | 22 | 0 | 204 |
