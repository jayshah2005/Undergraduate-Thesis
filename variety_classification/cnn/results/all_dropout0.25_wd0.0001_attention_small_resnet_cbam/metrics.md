# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.916 [0.907, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.988 | 0.996 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.872 | 0.820 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.000 | 0.996 |
| small ResNet + CBAM, attention pool | Vidal | 0.804 | 0.855 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 245 | 0 | 0 | 3 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 218 | 1 | 31 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| small ResNet + CBAM, attention pool | Vidal | 1 | 48 | 0 | 201 |
