# Writing notes (facts, numbers and citations)

These are bullet notes for writing the paper yourself. GLBIO follows the ISCB LLM policy ("papers/abstracts MUST be
written by humans"), so nothing here is meant to be pasted in as text. Numbers are as of 2026-12-16; freeze them at one
commit after the queue's final rebuild (~Dec 30). Source in brackets.

## Fixed in the .tex on 2026-12-16

- Vidal row of the disease table: 160 / 13 / 13 / 64 (FINAL 2026 labels). The draft used the interim labels.
- Removed "spanning roughly biweekly sessions over two months" from the indoor sentence. The indoor sessions ran Aug 12
  to Sep 3/4 (about 3 weeks). "Biweekly over two months" describes the 379 outdoor images (Jul 11, Jul 25, Aug 9–12,
  Sep 5: 59 + 92 + 128 + 100).
- Removed SVD-PGA / OSNMF-PGA from Related work and Methods.
- Six heads: "(no ECA, CBAM, or gated-attention pooling)" became "(no ECA or CBAM; gated-attention pooling)". The
  six-head models use gated attention (`run_moo.py`, `pooling="attention"`).

## Still to fix (needs a sentence from you)

- **SNV is for 204 bands only.** RGB pixels are normalised as r, g, b = each band / (R+G+B)
  (`\cite{gevers1999color}`, added to the bib).
  - SNV is per pixel for the CNNs; logistic regression uses each leaf's mean of the same normalised pixels
    [`ANALYSIS_PLAN.md`].
- **Cab Franc date.** By the camera clock, rows R1–R2 were imaged one afternoon and R3–R5 the next morning, and the
  folder is `Sept03042026`. Confirm whether Cab Franc spans Sep 3–4.
- **Can't check from the data:** the row numbers for Vidal, Chardonnay and Cab Franc; "2 vineyards"; "blurred or
  underexposed"; the SAM 2 details. Baco's rows 14–18 match its folder name.

## Related work: points and sources

Grapevine virus detection with hyperspectral imaging (none of these hold out whole field rows):

- Sawyer 2023 `sawyer2023phenotyping`:
  - GRBV and GLRaV leaves, 510–710 nm, RF and 3D-CNN;
  - up to 87% accuracy for infected vs healthy; co-infection hard to separate;
  - random splits.
- Gao 2020 `gao2020leafroll`: leafroll in a red-berried cultivar, before and after symptoms.
- Nguyen 2021 `nguyen2021gvcv`: grapevine vein-clearing virus, plant level, before symptoms, deep learning.
- Laroche-Pinel 2025 (Comput. Electron. Agric., GRBV in the vineyard; not in the bib yet):
  - 68.6% before symptoms;
  - 87% binary.
- Bendel 2020, Remote Sens. 12:1693 (GLRaV-1/3, white and red cultivars). The first author still needs checking, so
  it isn't in the bib.

Variety from spectra:

- Gutiérrez 2018 `gutierrez2018variety`: on-the-go field hyperspectral, MLP/SVM.
- López 2024 `lopez2024uav`: UAV hyperspectral, CNN.
- Portable NIR on leaves, 20 varieties, SVM/ANN: Sensors 2015 (PMC4658183); not in the bib yet.
- One search found no study using deep learning on hyperspectral leaf images for grapevine variety. That suggests a
  gap; one search can't confirm it.

Methods background already in the draft: ResNet, gated attention (Ilse), CBAM, ECA, MGDA, LibMTL, UPGrad. No PGA.

## Methods: facts to cover [`ANALYSIS_PLAN.md`]

- **Labels:** FINAL 2026 virus tests; one leaf per vine. The test (PCR) was probably run on other tissue of the vine,
  so the label is the vine's.
- **Folds:**
  - fold k tests field row Rk, validates on R(k+1), and trains on the other 3 rows;
  - in a pool, the same rows of every variety.
- **Inputs:**
  - the whole leaf, centred on a 212 × 212 canvas, no resizing; background 0 and masked;
  - 204 bands, or pseudo-RGB (640.0 / 548.5 / 461.0 nm, each a single ~3 nm band, not a broad camera channel).
- **Models:**
  - logistic regression on the leaf mean (standardised, class-balanced, C from 1e-5 to 1e3 chosen on the validation
    row's log-loss);
  - 12 CNNs: small CNN or small ResNet × plain / ECA / CBAM × mean or gated-attention pooling.
- **Training:**
  - batch 8; random 90° rotations and flips;
  - up to 80 epochs, early stopping on validation loss (patience 15);
  - disease losses weight each class equally;
  - 5 seeds (seed = 100·s + fold).
- **Grid:**
  - AdamW, learning rate {3e-4, 1e-3, 3e-3} × weight decay {1e-4, 1e-2, 1e-1} × dropout {0.25, 0.5} = 18 settings;
  - setting 1 is the plan's (1e-3, 1e-2, 0.5).
- **Two result sets:**
  - Set 1: each method keeps one setting on every fold, the one with the lowest validation loss (mean over seeds,
    then folds).
  - Set 2: each fold picks its own setting on its own validation row.
  - No model is picked across methods.
- **Six heads:**
  - 4 varieties + red blotch + leafroll; small CNN or small ResNet, gated attention;
  - aggregators: LS, MGDA, MGDA-GN / LN / LGN, UPGrad;
  - AdamW: weight decay 0.1, dropout 0.25, learning rate {3e-4, 1e-3, 3e-3};
  - SGD with momentum 0.9: weight decay 0.005, dropout 0.25, learning rate {1e-3, 3e-3, 1e-2, 3e-2, 1e-1};
  - one checkpoint for all tasks (lowest summed validation loss); aggregators computed in float64.
- **Scores:**
  - balanced accuracy (P ≥ 0.5 for disease; argmax for variety) and AUPRC;
  - each seed scored alone: one confusion matrix over the 5 test rows;
  - mean ± SD over the 5 seeds (since 2026-12-17; before, 95% CI from 2000 resamples).
- **Spectral analysis (also goes in Methods, as you asked):**
  - SNV leaf-mean spectra (average the leaf's pixels, then SNV);
  - R² = share of the total sum of squares between group means; p-values by permutation, with disease labels
    permuted within rows;
  - covariance PCA [`spectral_analysis/PCA/`].
- **Earlier designs:** `tables/earlier_methods.tex`, hyperspectral indoor leaves only (no iPhone or outdoor work).
  - It mixes interim and final labels and includes AUC rows. Tell me whether to keep those rows or drop them.
- **Pooled disease:** pooled models use all 998 leaves. The variety-only rule is the plan's reference for pooled
  disease. Given your "do not talk about how pooling inflates scores", decide whether the rule appears at all.

## Spectral results (Results subsection; figure `Fig/mean_spectra.pdf`)

- Variety explains R² = 0.510 of SNV spectral variance (chance 0.003, p = 0.001).
  - PC1 47.9% and PC2 34.2% of variance; η² variety 0.59 and 0.51.
- Disease class within variety: R² 0.011 overall. Per variety:
  - Chardonnay red blotch R² 0.069, p 0.001; largest difference near 703 nm (red edge);
  - Vidal red blotch R² 0.021, p 0.004;
  - Baco red blotch p 0.085;
  - leafroll not significant in any variety;
  - Cab Franc has 9 red-blotch negatives, too few to test.
- For scale, row within variety explains R² 0.083 overall (0.06–0.25 per variety), more than disease.
- Figure: (a) mean ± 1 SD per variety; (b) infected minus not, per variety, 95% CI.
  - Chardonnay and Vidal red blotch peak near 700–720 nm; Cab Franc leafroll is left out (1 positive).
- The PCA tables were built before the last label check. Rerun `pca_disease_class.py` before freezing the numbers.

## Variety section (204 bands done; RGB CNNs ~Dec 27) [`variety_classification/RESULTS.md`]

**Scores since 2026-12-17 (supervisor's request):** mean ± sample SD over the 5 seeds, each seed scored on all
5 test rows. No confidence intervals, no seed averaging of probabilities. Logistic regression is one fit (no SD).
Table rows come from `tables/make_variety_table.py` (writes `tables/variety.tex`; paste its rows into Table 3).

- **Chance:** BA 0.25, AUPRC 0.25.
- **Logistic regression:** 204 bands BA 0.885, AUPRC 0.963; RGB BA 0.675, AUPRC 0.693.
- **Set 1 CNNs, 204 bands (all 12):**
  - BA 0.876 to 0.912, AUPRC 0.932 to 0.969; SD over seeds 0.009 to 0.020;
  - best: small CNN + CBAM, mean, 0.912 ± 0.016; lowest: small ResNet, mean, 0.876 ± 0.012;
  - 3 CNNs below logistic regression on BA; only 3 above it on AUPRC.
  - attention vs mean: higher for all 3 ResNets (+0.009 to +0.019) and the plain CNN (+0.007); lower for CNN + ECA
    (−0.005) and CNN + CBAM (−0.012).
- **Set 2 (tuned per fold), 204 bands:**
  - BA 0.881 to 0.913 (best: small CNN + CBAM, mean, 0.913 ± 0.017); 3 below logistic regression; 4 above it on AUPRC;
  - vs set 1: 5 higher, 5 lower, 2 equal to three decimals.
- **Before the change** (seed ensemble with 95% CI) every CNN was above logistic regression (0.895 to 0.921). Scoring
  each seed alone lowers every CNN by 0.01 to 0.03, so averaging the seeds' probabilities was helping.
- **RGB CNNs:** pending (~Dec 27). The RGB logistic regression is much lower than 204 bands (0.675 vs 0.885).
- **Points you may want to add (new content, so ask first):**
  - Baco was imaged on white boards and the others on a grey backdrop;
  - Baco leaves are about 2× larger in pixels (mean 12.7k vs 5.0k–7.5k), and the CNNs see leaves at native size;
  - the leaf-mask edge ring is 1.5–2× brighter in the visible on Baco;
  - Vidal vs Cab Franc (same day, same setup) is the clean variety check; a per-class confusion matrix can show it.
