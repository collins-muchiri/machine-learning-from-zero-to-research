# Module 15: Computer Vision

> **Teaching status:** Complete teaching package proposed for review. This module follows Module 14 and uses CPU-runnable NumPy-first labs.

## At a glance

| Item | Description |
|---|---|
| Stage | 3: Deep learning and modern model families |
| Prerequisites | Modules 02–04, 06–07, 12 and 14 |
| Lessons | 10 |
| Practical notebooks | 3, numbered 43–45 |
| Core tools | Python, NumPy, Matplotlib; optional PyTorch and Torchvision |
| Capstone | Train, evaluate and audit an image classifier |

## Purpose and outcomes

Computer vision turns images and video into evidence a model can measure. By the end of this module, learners will inspect image tensors and colour spaces, derive convolution and pooling shapes, reason about CNN parameter sharing and receptive fields, design leakage-safe transfer learning, evaluate classification, detection and segmentation, explain augmentation and vision-transformer patch attention, and design responsible evaluation under distribution shift.

Core notebooks use deterministic synthetic images. They teach the operations and metrics, not real-world recognition accuracy. The applied case study and capstone describe how to extend the workflow to permitted Earth-observation imagery, including environmental monitoring and humanitarian assessment.

## Lessons

1. [Image representation, colour spaces and preprocessing](lessons-01-05.md#lesson-01-image-representation-colour-spaces-and-preprocessing)
2. [Convolution and pooling](lessons-01-05.md#lesson-02-convolution-and-pooling)
3. [CNN architectures and receptive fields](lessons-01-05.md#lesson-03-cnn-architectures-and-receptive-fields)
4. [Transfer learning and fine-tuning](lessons-01-05.md#lesson-04-transfer-learning-and-fine-tuning)
5. [Image classification](lessons-01-05.md#lesson-05-image-classification)
6. [Object detection](lessons-06-10.md#lesson-06-object-detection)
7. [Semantic and instance segmentation](lessons-06-10.md#lesson-07-semantic-and-instance-segmentation)
8. [Data augmentation and robustness](lessons-06-10.md#lesson-08-data-augmentation-and-robustness)
9. [Vision transformers](lessons-06-10.md#lesson-09-vision-transformers)
10. [Evaluation, dataset shift and responsible image use](lessons-06-10.md#lesson-10-evaluation-dataset-shift-and-responsible-image-use)

## Practical notebooks

| Notebook | Focus |
|---|---|
| [43: Image arrays and preprocessing](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/43_image_arrays_and_preprocessing.ipynb) | Image shapes, RGB-to-grayscale, scaling, resizing and synthetic image inspection |
| [44: Convolution, pooling and patches](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/44_convolution_pooling_and_patches.ipynb) | Filter responses, padding, stride, pooling, receptive fields and ViT patch tokens |
| [45: Vision metrics and robustness](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/45_vision_metrics_and_robustness.ipynb) | Classification baseline, box IoU, mask IoU, mean IoU and controlled corruption |

## Learning resources

- [Lessons 01–05](lessons-01-05.md) and [Lessons 06–10](lessons-06-10.md)
- [Worked examples](worked-examples.md)
- [Exercises and full solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and rubric](assessment.md)
- [Portfolio capstone](project.md)
- [References and source map](references.md)

## Implementation boundary

The reusable `src/module15` package provides transparent NumPy operations and tests. It is not a complete deep-learning framework, object detector or geospatial processing stack. PyTorch and Torchvision are optional paths. Pin versions and check model-weight terms and preprocessing before using a pretrained checkpoint.

## Earth-observation route

Copernicus Sentinel-2 is a useful open starting point for land-cover mapping, crop-condition screening, flood-extent estimation and environmental change analysis. Verify the Sentinel data legal notice and terms for every imagery product. Rights for third-party labels, derived products and portal materials must be checked separately. Record sensor bands, acquisition time, cloud mask, pixel size, coordinate reference system, resampling and label provenance. Split by geography and time before creating overlapping patches. Model outputs are screening evidence for expert review, not authoritative damage assessments or beneficiary lists.

## Continue

[Previous: Module 14, Neural Network Foundations](../module-14/index.md) · [Next: Module 16, Sequence Models and NLP](../module-16/index.md)
