# Module 15 case study: Defensible land-cover screening

## Scenario

A county environment team wants to screen recently acquired satellite tiles for broad land-cover patterns to help prioritise field visits. The model is a screening aid; it does not certify land ownership, determine household eligibility or replace an environmental assessment.

## Data and provenance

Use a documented source such as Copernicus Sentinel-2. Read the [Sentinel data legal notice](https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice) and [Copernicus Data Space terms](https://dataspace.copernicus.eu/terms-and-conditions). Sentinel imagery is available under the applicable legal notice; that does not automatically grant rights to third-party labels, derived products or portal materials.

Record product identifiers, acquisition timestamp, bands, processing level, cloud mask, pixel size, coordinate reference system, resampling, tile overlap and licence evidence. A polygon digitised from the same image is not independent ground truth. Prefer field-verified labels or an independent reference source with known date and positional accuracy. Record class definitions and label uncertainty.

| Field | Type | Required interpretation |
|---|---|---|
| scene_id | Text | Stable source-scene identifier |
| acquisition_date | Date | Date the sensor collected the image |
| band_set | Text/list | Spectral bands and their order |
| pixel_size | Numeric with unit | Ground sampling distance |
| cloud_mask | Mask/quality layer | Pixels excluded or flagged |
| region_id | Text | Geographic grouping used for split design |
| class_label | Categorical | Label definition and source |
| label_date | Date | Date the reference label applies to |
| label_source | Text | Field survey or independently sourced reference |

## Investigation questions

1. What decision is the screening layer intended to support, and what decisions must remain outside its scope?
2. Are sensor, bands, pixel size, processing level and acquisition dates compatible?
3. Are the labels independent of the imagery and appropriate to the prediction date?
4. How will spatial and temporal leakage be prevented?
5. Which classes are most consequential when missed or falsely identified?
6. Does transfer learning make sense for the target bands and geography?
7. Which shifts in season, cloud cover, sensor or region should be tested?
8. What evidence is required before an analyst accepts a model flag?

## Experimental protocol

1. Define prediction unit, classes, geography, time period and intended decision.
2. Document cloud/shadow masking and coordinate alignment.
3. Split spatial blocks or distinct regions, then reserve a later test period if temporal transfer matters.
4. Create patches only after splitting. Keep overlapping tiles and augmented versions of one source scene in one partition.
5. Establish a transparent baseline before training a CNN.
6. Compare with transfer learning only when input bands and checkpoint assumptions are compatible.
7. Report per-class precision/recall, macro-F1, confusion matrix and, for masks, class IoU and mean IoU.
8. Evaluate new regions, seasons, clouds and sensor differences separately.
9. Sample errors for expert review.

## Required deliverables

- A concise problem statement and data dictionary.
- A provenance and licence record with source identifiers.
- A map or diagram of the spatial/temporal split.
- A baseline and model comparison using the same evaluation design.
- Class-wise metrics and at least one robustness or transfer test.
- A sample of reviewed errors with explanations.
- A one-page decision note with uncertainty, limitations and stop-use conditions.

## Responsible use

The screening layer may identify candidate areas for review. Retain acquisition dates and uncertainty, provide a correction mechanism, restrict access to sensitive locations, and never trigger high-impact action without independent verification. Suspend use where sensor, geography, season or registration differs materially from the validated domain. Never infer an individual's vulnerability, household status or beneficiary eligibility from imagery alone.
