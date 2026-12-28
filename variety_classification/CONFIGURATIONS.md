# Variety: configurations tested

Setting numbers as on the category's `RESULTS.md` settings table (1 = the plan's; 2–18 the AdamW grid; six heads: the learning-rate sweep, AdamW 6 / 11 / 17 and SGD S5 / S11 / S17 / S23 / S29). A cell lists the settings finished with 5 seeds on all 5 folds; "–" means none yet.

## CNNs

| model | 204 bands | RGB |
|---|---|---|
| CNN + CBAM, attention pool | 1–18 | 1–18 |
| CNN + CBAM, mean pool | 1–18 | 1–18 |
| CNN + ECA, attention pool | 1–18 | 1–18 |
| CNN + ECA, mean pool | 1–18 | 1–18 |
| CNN, attention pool | 1–18 | 1–18 |
| CNN, mean pool | 1–18 | 1–18 |
| small ResNet + CBAM, attention pool | 1–18 | 1–18 |
| small ResNet + CBAM, mean pool | 1–18 | 1–18 |
| small ResNet + ECA, attention pool | 1–18 | 1–18 |
| small ResNet + ECA, mean pool | 1–18 | 1–18 |
| small ResNet, attention pool | 1–18 | 1–18 |
| small ResNet, mean pool | 1–18 | 1–18 |

## Logistic regression

| run folder | bands |
|---|---|
| `all` | 204 bands |
| `rgb` | RGB |
