# MOO (six-head models): configurations tested

Built by `report_runs.py` from the run folders on disk, so it lists what was actually trained. A cell gives the number of finished settings (folders), or of models for the six-head grid (settings × methods); "–" means not trained.

**Training settings.** *Plan*: AdamW, learning rate 0.001, weight decay 0.01, dropout 0.5. *AdamW grid*: learning rate 0.0003 / 0.001 / 0.003 × weight decay 1e-4 / 0.01 / 0.1 × dropout 0.25 / 0.5, the 17 combinations other than the plan's. *SGD grid* (six-head models only): momentum 0.9, learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 × weight decay 5e-5 / 5e-4 / 5e-3 × dropout 0.25 / 0.5, 30 combinations.

**Fixed for every CNN.** Whole leaf on a 212 × 212 canvas, pixels SNV-normalised (RGB: normalised r, g, b per pixel); batch 8; up to 80 epochs, early stopping with patience 15 on validation loss; augmentation; 5 folds, each holding out one field row, with the next row for validation. Plan models train 5 seeds; a grid setting trains seed 0, then seeds 1–4 on the folds where it had the lowest validation loss (tuning_grid/README.md).

## Six-head models

Attention pooling. Each network is trained with each of the eight methods (LS, MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, SVD-PGA, OSNMF-PGA, UPGrad) at each setting, with AdamW and with SGD. Each model keeps four checkpoints, the epoch with the lowest validation loss on the variety heads, on red blotch, on leafroll, or on all six; each head is scored from its own.

| network | plan, 204 bands | plan, RGB | AdamW grid, 204 bands | SGD grid, 204 bands |
|---|---|---|---|---|
| six-head CNN | ✓ 8 models (1 × 8 methods) | – | ✓ 136 models (17 × 8 methods) | ✓ 240 models (30 × 8 methods) |
| six-head small ResNet | ✓ 8 models (1 × 8 methods) | – | ✓ 136 models (17 × 8 methods) | ✓ 220 (+1 training) models (30 × 8 methods) |
