# Module 15 lessons, part 2: Computer Vision

## Lesson 06: Object detection

### Start with the idea
A classifier says what is in an image. A detector must also say where an object is, usually by predicting a class and a bounding box for each candidate.

### Learning objectives
Distinguish classification from detection; explain boxes, objectness, class scores, non-maximum suppression and IoU-based matching.

Classification assigns labels to an image. Detection predicts both *what* is present and *where* it is. A common box representation is `(x_min, y_min, x_max, y_max)`, although model APIs may instead return centre, width and height or normalised coordinates. The coordinate convention and image resize/padding transform must be inverted consistently before mapping predictions back to the original image.

Intersection over Union is the overlap of predicted box A and reference box B divided by their union:

\[
\operatorname{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|}.
\]

For two boxes, compute intersection width and height by clipping overlap at zero. Compute each box area, then union = area(A) + area(B) - intersection. Example: boxes of area 20 and 18 with intersection 10 have union 28 and IoU 10/28 = 0.357.

Detectors often produce many overlapping candidates. Non-maximum suppression (NMS) sorts candidates by score, keeps the highest-scoring box, and removes boxes with IoU above a chosen threshold with that kept box. NMS is post-processing, not a training algorithm. Class-aware NMS suppresses separately by class; class-agnostic NMS does not.

Average precision summarises a precision-recall curve for a class under a specified matching protocol and IoU threshold. Mean average precision averages the declared class/AP set. Always report thresholds, matching policy, class set, confidence filtering and whether difficult or ignored annotations are special-cased. Detector results are not comparable if protocols differ.

### Worked example
For A=[0,0,4,5] and B=[2,1,6,4], intersection is 2×3=6; areas are 20 and 12; union is 26; IoU is 6/26≈0.231.

### Practical connection
The `box_iou` helper computes one continuous-coordinate box overlap. It does not implement NMS or COCO-style AP. Those are extended framework labs, and their evaluation convention must be stated.

### Guided activity
For boxes A=[0,0,4,4] and B=[2,1,6,5], calculate intersection width, intersection height, both areas, union and IoU. Then describe what NMS does to two highly overlapping predictions.

### Knowledge check
1. Why must resize and padding transforms be reversed for box coordinates? 2. Is NMS part of gradient-based training? 3. Why must an mAP report state its IoU threshold and matching protocol?

**Answer guidance:** Predicted coordinates must be mapped back to the original image; NMS is normally post-processing; AP depends on the declared matching and threshold rules, so scores are not comparable without them.

### Apply and continue
Use the `box_iou` helper to test identical, disjoint and partially overlapping boxes. Explain why this helper alone is not a full detector evaluation.

## Lesson 07: Semantic and instance segmentation

### Learning objectives
Distinguish semantic, instance and panoptic segmentation; calculate class IoU and mean IoU; explain label-mask interpolation.

### Start with the idea
Segmentation turns an image into a map of labelled pixels. The task may ask which class each pixel belongs to or which individual object owns each pixel.

Semantic segmentation assigns a class to every pixel. Two buildings receive the same “building” label even when they are distinct objects. Instance segmentation assigns a separate identity to each object. Panoptic segmentation combines a semantic class map with instance IDs for countable objects and a defined representation for amorphous regions.

For one class:

\[
\operatorname{IoU}_c=\frac{TP_c}{TP_c+FP_c+FN_c}.
\]

A true positive is a pixel correctly assigned to class c, a false positive is a pixel predicted as c but belonging elsewhere, and a false negative is a reference pixel of class c missed by the model. Mean IoU is the arithmetic mean of the per-class IoUs over the declared class set. State how absent classes are handled: this course helper ignores classes with zero union by default.

Example: TP=12, FP=3 and FN=5 gives IoU=12/(12+3+5)=0.60. Pixel accuracy can be high while mean IoU is poor when a dominant background class hides failures on rare roads, buildings or water classes.

For geospatial segmentation, do not resize integer label masks with bilinear interpolation. Use nearest-neighbour sampling to preserve class IDs. Maintain alignment between imagery, masks, georeferencing and nodata regions.

### Worked example
A class has TP=24, FP=6 and FN=10. Its intersection-over-union is 24/(24+6+10)=24/40=0.60. A second class has IoU 0.30; if both classes are included equally, mean IoU is (0.60+0.30)/2=0.45. This average can differ substantially from pixel accuracy when background dominates.

### Guided activity
Create a two-class confusion table for pixels and calculate each class's TP, FP and FN. Compare mean IoU with overall pixel accuracy.

### Knowledge check
1. How does instance segmentation differ from semantic segmentation? 2. Why is bilinear interpolation unsafe for integer class masks? 3. What should be stated when a class is absent from the reference and prediction?

**Answer guidance:** Instance segmentation separates individual objects; bilinear interpolation creates invalid intermediate class IDs; report the absent-class convention, such as excluding zero-union classes from the mean.

### Apply and continue
Check the class-absence behaviour of `mask_iou` in Notebook 45 and document the convention in any report.

## Lesson 08: Data augmentation and robustness

### Learning objectives
Select label-preserving augmentations; separate training augmentation from evaluation; design a controlled robustness test.

### Start with the idea
Augmentation creates altered training examples. It is useful only when the altered image still represents the same target under the task definition.

Augmentation creates modified training examples. Horizontal flips, crops, rotations, colour jitter and small noise can increase variation, but a transformation is useful only if the task label remains valid. Flipping text, road direction, medical laterality or directional satellite patterns may change the meaning. A transformation pipeline is a domain assumption that must be justified, not a generic checkbox.

Fit normalisation statistics and other learned preprocessing on training data only. Apply augmentation to training examples. Select transformations and hyperparameters using validation evidence. Keep the final test set independent. If tiles or frames come from one source scene, split source scenes or geographic blocks before patch extraction and augmentation; otherwise near-duplicate content leaks across sets.

Robustness testing changes an input condition that could plausibly occur at deployment: blur, brightness, haze, compression, seasonal variation, sensor change or geographic transfer. Report clean and shifted scores together. A lower score may reveal that the new condition is outside the validated operating domain.

### Worked example
Suppose the label is 'text contains a negation'. A horizontal flip may reverse the visual order of characters and make the input unreadable, so it is not a safe generic augmentation. For a scene classifier, a small brightness change may be reasonable if brightness itself is not the label and the change is within the expected sensor range.

### Guided activity
For a road-damage image task, classify horizontal flip, 90-degree rotation, brightness change, blur and crop as acceptable, conditional or unacceptable. Justify each using the image's physical orientation and target definition.

### Knowledge check
1. Why should augmentation happen after source-level splitting? 2. What is the difference between robustness testing and ordinary augmentation? 3. Why should clean and shifted scores both be reported?

**Answer guidance:** Splitting first prevents augmented relatives leaking across partitions; robustness testing probes plausible deployment changes, while augmentation changes training examples; paired scores show the performance cost of the shift.

### Apply and continue
Build a small perturbation table in Notebook 45 and state the conditions under which the model should not be used.

## Lesson 09: Vision transformers

### Learning objectives
Calculate image patch counts and attention-score size; explain patch embedding and positional information in a vision transformer.

### Start with the idea
A vision transformer converts an image into a sequence of patch tokens. The model then uses attention to combine information between patches rather than relying only on local convolution filters.

A ViT converts an image into a sequence. For image height H and width W divided into square patches of side P, where dimensions are divisible by P:

\[
N=\frac{H}{P}\times\frac{W}{P}.
\]

A 224×224 image with 16×16 patches produces 14×14=196 patch tokens. Each patch is flattened and projected to embedding dimension D. A class token may be prepended. Position embeddings provide information about patch order because attention alone is permutation equivariant.

For query Q, key K and value V, scaled dot-product attention is:

\[
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V.
\]

The dot product measures query-key compatibility. Dividing by √d_k controls score scale as feature dimension changes. Softmax turns scores into weights that sum to one along the key dimension. The weighted sum of values is the contextual representation.

Dense self-attention forms an N×N score matrix per head. Doubling patch count multiplies pairwise score entries by four. Smaller patches retain finer detail but increase token count, computation and memory.

### Worked example
A 128×128 image with 8×8 patches produces 16×16=256 tokens. One head's score matrix has 256²=65,536 entries per image, before other heads or layers.

The notebook extracts flattened patches; it does not train a ViT. Framework labs should record model configuration, pretrained-weight licence, preprocessing, hardware and checkpoint provenance.

### Guided activity
Calculate token counts and one-head score-matrix entries for 128×128 images with patch sizes 16 and 8. Explain the compute-memory trade-off.

### Knowledge check
1. Why does attention need positional information? 2. What does the square-root scaling term do? 3. Does the Module 15 patch-extraction notebook train a ViT?

**Answer guidance:** Without position information the model lacks explicit order; scaling controls dot-product magnitude as key dimension changes; no, the notebook demonstrates patch extraction and attention arithmetic.

### Apply and continue
Annotate a patch grid with row and column positions, then compare its sequence representation with a convolutional feature map.

## Lesson 10: Evaluation, dataset shift and responsible image use

### Learning objectives
Design group-aware spatial or temporal evaluation; identify dataset shift; specify responsible-use safeguards and stop-use conditions.

### Start with the idea
A random split is not automatically independent. Two image tiles can look almost identical because they come from the same scene, location, camera or acquisition date.

A random image split can overestimate performance when images share a scene, patient, camera, geographic tile or acquisition date. Use group-aware splits for correlated sources and spatial or temporal holdouts when intended use involves new places or future periods. Fit data-dependent preprocessing on training data only. Keep the test set untouched until model and threshold choices are complete.

Dataset shift occurs when deployment inputs, labels or the relationship between inputs and labels differ from those represented in training. Covariate shift concerns the input distribution; label shift concerns class proportions; concept drift concerns the relationship between inputs and outcomes. Monitor shifts in resolution, season, cloud cover, sensor, geography, class frequency and annotation practice. An aggregate metric cannot establish that every subgroup is safe.

For satellite and humanitarian workflows, disclose acquisition dates, sensor and bands, cloud masks, geospatial resolution, coordinate reference system, resampling, label uncertainty and geographic coverage. Protect household locations and sensitive infrastructure. Have trained analysts verify important outputs against independent evidence. Provide correction routes and a stop-use rule for material distribution shift, unreliable registration or absent reference data. A computer-vision model is a decision-support component, not an authority. Never infer individual vulnerability or beneficiary eligibility from imagery alone.

### Exit task
Design a spatially held-out evaluation for an image classifier. State the intended decision, source groups, class-wise metrics, shift tests, privacy controls, human review and conditions that suspend use.

### Worked example
Imagine 100 overlapping tiles from each of three counties. A random 80/20 tile split may put neighbouring tiles from every county in both partitions. A spatial holdout that reserves one county for testing asks a harder but more relevant question: does the model transfer to a new area?

### Guided activity
Design a test plan for a model intended for a new county next rainy season. Specify spatial groups, temporal holdout, class-wise metrics, shift tests, human review and a stop-use rule.

### Knowledge check
1. What is covariate shift? 2. Why is aggregate accuracy insufficient for high-impact decisions? 3. Name two conditions that should suspend use.

**Answer guidance:** Covariate shift is a change in the input distribution; aggregate accuracy can hide subgroup or rare-class errors; examples include severe sensor/geography shift, poor georegistration, missing reference evidence or privacy incidents.

### Apply and continue
Use the Module 15 case-study checklist to prepare a one-page deployment-readiness decision. Never infer household eligibility or individual vulnerability from imagery alone.
