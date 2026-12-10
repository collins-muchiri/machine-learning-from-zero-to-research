# Module 15: Computer Vision

> **Teaching status:** Published. Instructional-standard review in progress.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 3: Deep learning and modern model families |
| Prerequisites | Modules 02–04, 06–07, 12 and 14; Python, NumPy arrays, probability and model evaluation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 43–45 |
| Main tools | Python, NumPy, Matplotlib; optional PyTorch and Torchvision |
| Capstone | Build, evaluate and audit an image-classification workflow |

## Why this module matters

A computer-vision model converts an image into numerical representations and uses them to make predictions. Understanding a model requires more than knowing its architecture. Learners must understand image shape, channels, pixel ranges, convolution, receptive fields, transfer learning, class imbalance, detection and segmentation metrics, and the way image sources can leak across a train/test split.

This module makes those decisions inspectable. Learners calculate filter responses, derive output shapes and parameter counts, work through intersection-over-union, inspect image patches and compare class-wise metrics. The applied pathway uses Earth-observation examples to show why spatial validation, metadata, label provenance and human verification matter.

All starter images are **synthetic teaching fixtures**. They demonstrate transformations and metrics; they do not establish recognition accuracy, fairness or operational validity for a real location or population.

## Learning outcomes

By the end of this module, learners should be able to:

1. Explain pixels, image dimensions, channel order, bit depth and common colour representations.
2. Inspect image arrays and select preprocessing appropriate to the source data and model.
3. Calculate a convolution response and derive output dimensions for stride and padding.
4. Calculate convolution parameter counts and receptive fields across layers.
5. Explain CNN feature maps, parameter sharing, downsampling and common architecture patterns.
6. Distinguish feature extraction from fine-tuning and identify transfer-learning assumptions.
7. Explain image classification, detection and segmentation as different prediction tasks.
8. Calculate cross-entropy, box intersection-over-union and class-wise segmentation IoU.
9. Explain image augmentation, patch tokenisation and scaled dot-product attention in vision transformers.
10. Design leakage-safe spatial or temporal evaluation and report class-wise performance.
11. Identify dataset shift, provenance, privacy and responsible-use risks in image workflows.
12. Produce a reproducible image-model study with a baseline, robustness check and limitations.

## Prerequisite readiness

You should be comfortable with Python functions, NumPy array indexing and broadcasting, matrix multiplication, probability, train/validation/test separation and basic classification metrics. Review Module 02 for arrays and linear algebra, Module 04 for probability, Module 07 for evaluation, Module 12 for feature representation and Module 14 for neural-network foundations.

## Learning pathway

1. Represent images as arrays and inspect channels, ranges and colour spaces.
2. Apply preprocessing and explain the information it changes.
3. Calculate convolution, padding, stride and pooling.
4. Trace CNN dimensions, parameter sharing and receptive fields.
5. Design a transfer-learning experiment without data leakage.
6. Compare classification outputs and class-wise metrics.
7. Understand object boxes, NMS and detection evaluation.
8. Distinguish semantic and instance segmentation.
9. Select label-preserving augmentation and probe robustness.
10. Connect patch tokens, attention, dataset shift and responsible image use.

## Visual overview

![A computer-vision workflow from image acquisition and metadata through preprocessing, model representation, task-specific prediction, spatial evaluation and analyst review.](../assets/learning/module-15-vision-workflow.svg)

**What to notice:** The workflow begins with data provenance and image metadata. Model architecture is only one stage; spatial splitting, task-specific metrics and human review determine whether the resulting evidence is defensible.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [43: Image arrays and preprocessing](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/43_image_arrays_and_preprocessing.ipynb) | Shapes, colour conversion, scaling, resizing and synthetic image inspection | 1, 4 |
| [44: Convolution, pooling and patches](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/44_convolution_pooling_and_patches.ipynb) | Filter responses, padding, stride, pooling, receptive fields and ViT patches | 2, 3, 9 |
| [45: Vision metrics and robustness](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/45_vision_metrics_and_robustness.ipynb) | Classification baseline, box IoU, mask IoU, mean IoU and controlled corruption | 5–8, 10 |

## Reusable Python package

The tested Python package in src/module15 provides transparent NumPy operations for image normalisation, RGB-to-grayscale conversion, nearest-neighbour resizing, horizontal flipping, two-dimensional cross-correlation, max pooling, image patch extraction, box IoU and mask IoU. The package is intentionally small and educational. It is not a complete CNN training framework, object detector, segmentation system or geospatial processing stack.

## Framework choice and data boundary

The core package and notebooks run with the repository's NumPy and Matplotlib environment. PyTorch and Torchvision are optional extensions for model training and pretrained checkpoints. A checkpoint's input preprocessing, source domain, model weights and licence must be checked separately. Do not make the required learning path depend on GPU access or a large download.

For the Earth-observation route, record sensor, bands, acquisition time, product identifier, cloud mask, pixel size, coordinate reference system, resampling and label provenance. Check the Sentinel data legal notice for imagery and check rights for third-party labels or derived products separately. Split by geography and time before creating overlapping patches. Model outputs are screening evidence for trained review, not authoritative damage assessments or beneficiary lists.

## Assessment overview

| Component | Weight |
|---|---:|
| Image representation and preprocessing | 10% |
| Convolution, pooling and receptive-field reasoning | 15% |
| CNN design and transfer learning | 15% |
| Classification, detection and segmentation evaluation | 20% |
| Robustness and spatial validation | 15% |
| Reproducible portfolio capstone | 20% |
| Communication and responsible-use reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See the [assessment and marking rubric](assessment.md).

## Module resources

- [Lessons 01–05](lessons-01-05.md) and [Lessons 06–10](lessons-06-10.md)
- [Worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Portfolio capstone](project.md)
- [References and lesson-to-source map](references.md)

## Completion criteria

Complete all ten lessons, attempt the exercises, execute notebooks 43–45 from clean kernels, calculate at least one convolution response and two image metrics by hand, explain the split design used in the case study, and submit the capstone with reproducible code, class-wise evaluation, provenance, a robustness check and explicit limitations.

## Continue through the course

[Previous: Module 14, Neural Network Foundations](../module-14/index.md)

[Next: Module 16, Sequence Models and Natural Language Processing](../module-16/index.md)
