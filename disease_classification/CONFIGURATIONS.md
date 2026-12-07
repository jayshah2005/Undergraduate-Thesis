# Disease: configurations tested

Built by `report_runs.py` from the run folders on disk, so it lists what was actually trained. A cell gives the number of finished settings (folders), or of models for the six-head grid (settings × methods); "–" means not trained.

**Training settings.** *Plan*: AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5. *AdamW grid*: learning rate 0.0003 / 0.001 / 0.003 × weight decay 1e-4 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 combinations other than the plan's. *SGD grid* (six-head models only): momentum 0.9, learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 × weight decay 5e-5 / 5e-4 / 5e-3 × dropout 0.25 / 0.5, 30 combinations.

**Fixed for every CNN.** Whole leaf on a 212 × 212 canvas, pixels SNV-normalised (RGB: normalised r, g, b per pixel); batch 8; up to 80 epochs, early stopping with patience 15 on validation loss; augmentation; 5 folds, each holding out one field row, with the next row for validation. Plan models train 5 seeds; a grid setting trains seed 0, then seeds 1–4 on the folds where it had the lowest validation loss (tuning_grid/README.md).

## CNNs

Leafroll and red blotch are trained and scored separately. Each cell gives the number of finished settings and the leaf sets (listed below) they were trained on.

| model | plan, 204 bands | plan, RGB | AdamW grid, 204 bands | AdamW grid, RGB |
|---|---|---|---|---|
| CNN + CBAM, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| CNN + CBAM, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | ✓ 17 on all 998 | – |
| CNN + ECA, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| CNN + ECA, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| CNN, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| CNN, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | ✓ 17 on all 5 leaf sets | – |
| small ResNet + CBAM, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 3 leaf sets, not all 998 or Baco + Chardonnay + Vidal | – | – |
| small ResNet + CBAM, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 3 leaf sets, not all 998 or Baco + Chardonnay + Vidal | – | – |
| small ResNet + ECA, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| small ResNet + ECA, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| small ResNet, attention pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | – | – |
| small ResNet, mean pool | ✓ 1 on all 5 leaf sets | ✓ 1 on 4 leaf sets, not Baco + Chardonnay + Vidal | ✓ 17 on all 5 leaf sets | – |

Leaf sets and tasks:

| leaf set | leafroll | red blotch |
|---|---|---|
| all 998 | ✓ | ✓ |
| Baco + Chardonnay + Vidal | – | ✓ |
| Baco only | ✓ | ✓ |
| Chardonnay only | ✓ | ✓ |
| Vidal only | ✓ | ✓ |

Pooled leafroll trains on Baco + Chardonnay + Vidal only (Cab Franc has 1 leafroll leaf in 250), also inside the "all 998" folders.

## Logistic regression

Per-pixel SNV, the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 logistic regression with balanced class weights; C from 1e-5 to 1e3 chosen by validation log-loss.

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
