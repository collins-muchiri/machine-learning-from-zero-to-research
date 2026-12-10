# Module 15 lessons, part 2: Computer Vision

## Lesson 06: Object detection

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

## Lesson 07: Semantic and instance segmentation

Semantic segmentation assigns a class to every pixel. Two buildings receive the same “building” label even when they are distinct objects. Instance segmentation assigns a separate identity to each object. Panoptic segmentation combines a semantic class map with instance IDs for countable objects and a defined representation for amorphous regions.

For one class:

\[
\operatorname{IoU}_c=\frac{TP_c}{TP_c+FP_c+FN_c}.
\]

A true positive is a pixel correctly assigned to class c, a false positive is a pixel predicted as c but belonging elsewhere, and a false negative is a reference pixel of class c missed by the model. Mean IoU is the arithmetic mean of the per-class IoUs over the declared class set. State how absent classes are handled: this course helper ignores classes with zero union by default.

Example: TP=12, FP=3 and FN=5 gives IoU=12/(12+3+5)=0.60. Pixel accuracy can be high while mean IoU is poor when a dominant background class hides failures on rare roads, buildings or water classes.

For geospatial segmentation, do not resize integer label masks with bilinear interpolation. Use nearest-neighbour sampling to preserve class IDs. Maintain alignment between imagery, masks, georeferencing and nodata regions.

## Lesson 08: Data augmentation and robustness

Augmentation creates modified training examples. Horizontal flips, crops, rotations, colour jitter and small noise can increase variation, but a transformation is useful only if the task label remains valid. Flipping text, road direction, medical laterality or directional satellite patterns may change the meaning. A transformation pipeline is a domain assumption that must be justified, not a generic checkbox.

Fit normalisation statistics and other learned preprocessing on training data only. Apply augmentation to training examples. Select transformations and hyperparameters using validation evidence. Keep the final test set independent. If tiles or frames come from one source scene, split source scenes or geographic blocks before patch extraction and augmentation; otherwise near-duplicate content leaks across sets.

Robustness testing changes an input condition that could plausibly occur at deployment: blur, brightness, haze, compression, seasonal variation, sensor change or geographic transfer. Report clean and shifted scores together. A lower score may reveal that the new condition is outside the validated operating domain.

## Lesson 09: Vision transformers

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

## Lesson 10: Evaluation, dataset shift and responsible image use

A random image split can overestimate performance when images share a scene, patient, camera, geographic tile or acquisition date. Use group-aware splits for correlated sources and spatial or temporal holdouts when intended use involves new places or future periods. Fit data-dependent preprocessing on training data only. Keep the test set untouched until model and threshold choices are complete.

Dataset shift occurs when deployment inputs, labels or the relationship between inputs and labels differ from those represented in training. Covariate shift concerns the input distribution; label shift concerns class proportions; concept drift concerns the relationship between inputs and outcomes. Monitor shifts in resolution, season, cloud cover, sensor, geography, class frequency and annotation practice. An aggregate metric cannot establish that every subgroup is safe.

For satellite and humanitarian workflows, disclose acquisition dates, sensor and bands, cloud masks, geospatial resolution, coordinate reference system, resampling, label uncertainty and geographic coverage. Protect household locations and sensitive infrastructure. Have trained analysts verify important outputs against independent evidence. Provide correction routes and a stop-use rule for material distribution shift, unreliable registration or absent reference data. A computer-vision model is a decision-support component, not an authority. Never infer individual vulnerability or beneficiary eligibility from imagery alone.

### Exit task
Design a spatially held-out evaluation for an image classifier. State the intended decision, source groups, class-wise metrics, shift tests, privacy controls, human review and conditions that suspend use.
