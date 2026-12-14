# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.903 [0.892, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.911 | 0.978 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.908 | 0.835 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.988 | 0.984 |
| small ResNet + CBAM, attention pool | Vidal | 0.804 | 0.824 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 226 | 0 | 1 | 21 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 227 | 3 | 20 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 1 | 247 | 2 |
| small ResNet + CBAM, attention pool | Vidal | 5 | 44 | 0 | 201 |
