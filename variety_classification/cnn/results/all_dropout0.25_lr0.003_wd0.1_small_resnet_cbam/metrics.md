# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.918 [0.905, 0.929] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.992 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.804 | 0.893 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.972 | 0.996 |
| small ResNet + CBAM, mean pool | Vidal | 0.904 | 0.799 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 201 | 1 | 48 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 243 | 7 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 24 | 0 | 226 |
