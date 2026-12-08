# Whole-leaf CNN, one variety at a time

Does a CNN trained on one variety's leaves only find disease better than that variety's mean-spectrum baseline? One
model per variety: Baco, Chardonnay and Vidal. Cab Franc sits out (1 leaf with leafroll, 9 without red blotch).

The network, training and scoring are `../cnn/`'s (same 212 × 212 canvas; SNV per
pixel, backbones including ECA and CBAM, mean or attention pooling, 5 seeds, balanced accuracy at P ≥ 0.5);
these scripts only loop over the varieties.

| file | what it is |
|---|---|
| `run_within_variety.py` | trains each variety's task × pooling × seed × fold; skips folds already saved; writes `logs/<run>.log` |
| `plot_architecture.py` | poster schematics of the network → `figures/architecture.png` (small CNN) and `figures/architecture_<backbone>.png` for each other backbone, drawn at the same scale |
| `results/<variety>[_rgb]/` | `final_report.md` and `metrics.md` (written by `report_runs.py` at the repo root), `config.json`, saved test and validation predictions per fold |
| `results/<variety>[_rgb]_<backbone>/` | another backbone's runs |

```bash
cd disease_classification/within_variety_disease_cnn
../../.venv/bin/python -u run_within_variety.py                  # Baco, Chardonnay, Vidal; leafroll + red blotch
../../.venv/bin/python -u run_within_variety.py --bands rgb      # RGB bands only
../../.venv/bin/python -u plot_architecture.py
../../.venv/bin/python -u run_within_variety.py --backbone small_resnet_cbam  # CBAM inside the small ResNet
# also: --variety Vidal (one or more), --task any both, --no-augmentation, --dropout <value>, --backbone <name>, --pooling <names>, --smoke
```
