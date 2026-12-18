# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.881 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.890 ± 0.080 | 0.988 ± 0.016 |
| small ResNet + ECA, attention pool | Cab Franc | 0.856 ± 0.057 | 0.828 ± 0.082 |
| small ResNet + ECA, attention pool | Chardonnay | 0.984 ± 0.007 | 0.925 ± 0.084 |
| small ResNet + ECA, attention pool | Vidal | 0.795 ± 0.083 | 0.820 ± 0.082 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 220.6 | 0.8 | 8.8 | 17.8 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 214.0 | 8.6 | 27.2 |
| small ResNet + ECA, attention pool | Chardonnay | 0.2 | 1.6 | 246.0 | 2.2 |
| small ResNet + ECA, attention pool | Vidal | 2.2 | 44.4 | 4.6 | 198.8 |
