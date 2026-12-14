# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.903 [0.891, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.972 | 0.992 |
| small ResNet + ECA, attention pool | Cab Franc | 0.848 | 0.838 |
| small ResNet + ECA, attention pool | Chardonnay | 0.964 | 0.996 |
| small ResNet + ECA, attention pool | Vidal | 0.828 | 0.796 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 241 | 0 | 0 | 7 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 212 | 1 | 37 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 241 | 9 |
| small ResNet + ECA, attention pool | Vidal | 2 | 41 | 0 | 207 |
