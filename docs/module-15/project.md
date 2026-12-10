# Module 15 capstone: A reproducible image-classification study

## Project brief

Build and evaluate a reproducible image workflow that compares a transparent baseline with a CNN or suitable pretrained image encoder. Analyse class-wise errors and test one plausible robustness condition. Demonstrate a defensible process, not merely a high score. Synthetic starter data are suitable for the required course notebooks; a real-data extension must have documented rights and independent reference labels.

## Required stages

### 1. Problem framing and baseline
Define the prediction unit, users, intended decision, geography, period and false-positive/false-negative consequences. Describe class balance and implement a simple baseline.

### 2. Data provenance and preparation
Record source, licence, product/checkpoint version, sensor, bands, acquisition time, image dimensions, pixel size, coordinate reference system, label source and missingness. Explain all resizing, normalisation and masking steps.

### 3. Split and leakage control
Create train, validation and test groups before patch extraction or augmentation. Use spatial or temporal holdouts when the intended use involves new places or future periods. Keep overlapping tiles and augmented variants of one source scene in one partition.

### 4. Model and mathematical explanation
Describe the model family, layer dimensions, trainable parameters and input assumptions. Include a convolution or receptive-field calculation and explain the output semantics.

### 5. Controlled experiments
Compare a baseline with a CNN or adapted image encoder. Keep the split fixed. Record model settings, parameter counts, metrics and elapsed time. Include a controlled shift or corruption experiment.

### 6. Evaluation and error analysis
Report confusion matrix, per-class precision/recall/F1, macro-F1 and calibration where relevant. For detection or segmentation extensions, state box matching, IoU threshold, class set and absent-class convention. Review at least ten representative errors.

### 7. Responsible interpretation and reproducibility
Discuss privacy, location exposure, label uncertainty, human review and stop-use conditions. Record seed, split manifest, software versions, hardware, commands and limitations.

## Deliverables

Executable notebook/scripts and pinned environment; permitted data provenance and split manifest without sensitive data; baseline/model comparison; class-wise metrics; robustness results; at least ten reviewed errors; a 1,500–2,500-word technical report; and a one-page deployment-readiness decision.

## Acceptance criteria

- [ ] The prediction target, intended user and decision boundary are defined.
- [ ] Data source, licence, labels and image metadata are documented.
- [ ] A baseline is included.
- [ ] Spatial/temporal leakage is prevented before patching and augmentation.
- [ ] Model structure, dimensions and preprocessing are explained.
- [ ] Class-wise metrics and relevant task-specific conventions are reported.
- [ ] At least one robustness condition is tested.
- [ ] Representative errors and limitations are discussed.
- [ ] Reproduction instructions and software versions are recorded.
- [ ] Human verification, privacy and stop-use safeguards are explicit.

## Suggested submission

~~~text
computer-vision-capstone/
├── README.md
├── data/
│   └── provenance-and-split-manifest.md
├── notebooks/
├── src/
├── tests/
└── reports/
    ├── model-design.md
    ├── evaluation.md
    ├── error-analysis.md
    └── deployment-readiness.md
~~~
