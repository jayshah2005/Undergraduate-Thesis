# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `disease_classification/cnn/results/baco_chardonnay_vidal_dropout0.25_lr0.0003_wd0.0001_small_resnet`.

**What finished.**

- Red blotch, small ResNet, mean pool: 5 seeds × 5 folds
