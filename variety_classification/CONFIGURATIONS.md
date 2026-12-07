# Variety: configurations tested

Built by `report_runs.py` from the run folders on disk, so it lists what was actually trained. A cell gives the number of finished settings (folders), or of models for the six-head grid (settings × methods); "–" means not trained.

**Training settings.** *Plan*: AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5. *AdamW grid*: learning rate 0.0003 / 0.001 / 0.003 × weight decay 1e-4 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 combinations other than the plan's. *SGD grid* (six-head models only): momentum 0.9, learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 × weight decay 5e-5 / 5e-4 / 5e-3 × dropout 0.25 / 0.5, 30 combinations.

**Fixed for every CNN.** Whole leaf on a 212 × 212 canvas, pixels SNV-normalised (RGB: normalised r, g, b per pixel); batch 8; up to 80 epochs, early stopping with patience 15 on validation loss; augmentation; 5 folds, each holding out one field row, with the next row for validation. Plan models train 5 seeds; a grid setting trains seed 0, then seeds 1–4 on the folds where it had the lowest validation loss (tuning_grid/README.md).

## CNNs

One model per cell and setting, scored on the four varieties.

| model | plan, 204 bands | plan, RGB | AdamW grid, 204 bands | AdamW grid, RGB |
|---|---|---|---|---|
| CNN + CBAM, attention pool | ✓ 1 | ✓ 1 | – | – |
| CNN + CBAM, mean pool | ✓ 1 | ✓ 1 | – | – |
| CNN + ECA, attention pool | ✓ 1 | ✓ 1 | – | – |
| CNN + ECA, mean pool | ✓ 1 | ✓ 1 | – | – |
| CNN, attention pool | ✓ 1 | ✓ 1 | – | – |
| CNN, mean pool | ✓ 1 | ✓ 1 | ✓ 17 | – |
| small ResNet + CBAM, attention pool | ✓ 1 | ✓ 1 | – | – |
| small ResNet + CBAM, mean pool | ✓ 1 | ✓ 1 | – | – |
| small ResNet + ECA, attention pool | ✓ 1 | ✓ 1 | – | – |
| small ResNet + ECA, mean pool | ✓ 1 | ✓ 1 | – | – |
| small ResNet, attention pool | ✓ 1 | ✓ 1 | – | – |
| small ResNet, mean pool | ✓ 1 | ✓ 1 | ✓ 17 | – |

## Logistic regression

Per-pixel SNV, the leaf's mean spectrum (204 numbers, or 3 on RGB), standardised, L2 logistic regression with balanced class weights; C from 1e-5 to 1e3 chosen by validation log-loss.

| run folder | bands |
|---|---|
| `all` | 204 bands |
| `rgb` | RGB |
