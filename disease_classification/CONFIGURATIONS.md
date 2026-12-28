# Disease: configurations tested

Setting numbers as on the category's `RESULTS.md` settings table (1 = the plan's; 2–18 the AdamW grid; six heads: the learning-rate sweep, AdamW 6 / 11 / 17 and SGD S5 / S11 / S17 / S23 / S29). A cell lists the settings finished with 5 seeds on all 5 folds; "–" means none yet.

## Leafroll

| model | Baco only, 204 bands | Chardonnay only, 204 bands | Vidal only, 204 bands | all 998, 204 bands | Baco only, RGB | Chardonnay only, RGB | Vidal only, RGB | all 998, RGB |
|---|---|---|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + CBAM, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + ECA, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + ECA, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + CBAM, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + CBAM, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + ECA, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + ECA, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |

## Red blotch

| model | Baco only, 204 bands | Chardonnay only, 204 bands | Vidal only, 204 bands | all 998, 204 bands | Baco only, RGB | Chardonnay only, RGB | Vidal only, RGB | all 998, RGB |
|---|---|---|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + CBAM, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + ECA, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN + ECA, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| CNN, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + CBAM, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + CBAM, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + ECA, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet + ECA, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet, attention pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |
| small ResNet, mean pool | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 | 1–18 |

## Logistic regression

| run folder | bands |
|---|---|
| `all` | 204 bands |
| `all_rgb` | RGB |
| `baco` | 204 bands |
| `baco_chardonnay_vidal` | 204 bands |
| `baco_chardonnay_vidal_rgb` | RGB |
| `baco_rgb` | RGB |
| `chardonnay` | 204 bands |
| `chardonnay_rgb` | RGB |
| `vidal` | 204 bands |
| `vidal_rgb` | RGB |
