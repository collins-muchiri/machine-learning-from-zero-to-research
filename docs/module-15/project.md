# Module 15 portfolio capstone: Image classification with a robustness audit

Build a reproducible study comparing a transparent baseline with a CNN or suitable pretrained image encoder. Analyse class-wise errors and test one plausible robustness condition. Demonstrate a defensible process, not merely a high score.

## Data requirements

Use synthetic starter data for the required notebooks. For an extension, select an openly usable dataset or source imagery with documented terms. Copernicus Sentinel data are available under the [Sentinel data legal notice](https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice). Check rights for labels, derived data and additional materials separately. Do not commit large, restricted or personally identifying imagery.

## Required stages

1. Define task, prediction unit, users, geography, period and false-positive/false-negative consequences.
2. Audit provenance, licence, resolution, bands, missingness, cloud handling and class balance.
3. Create train, validation and test groups before patch extraction or augmentation; use spatial/temporal holdouts when appropriate.
4. Establish a baseline and compare it with a CNN or adapted image encoder.
5. Explain architecture, trainable layers and compute budget.
6. Report confusion matrix, per-class precision/recall/F1, macro-F1 and calibration where relevant.
7. Evaluate an independent perturbation or domain shift.
8. Inspect representative errors, including spatial clusters and difficult classes.
9. Review privacy, consent, location exposure, label limitations and human oversight.
10. Publish reproducibility instructions and a statement of what the model cannot support.

## Deliverables

Executable notebook/scripts and pinned environment; data provenance and split manifest without sensitive data; baseline/model comparison; class-wise metrics; robustness results; at least ten reviewed errors; a 1,500–2,500-word technical report; and a one-page deployment-readiness decision.

## Acceptance

Work must be reproducible, use permitted data, prevent source-level leakage, report class-wise outcomes and distinguish synthetic demonstrations from evidence on real imagery.
