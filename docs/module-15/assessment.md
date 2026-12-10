# Module 15 assessment and marking rubric

| Component | Weight |
|---|---:|
| Image representation and preprocessing | 10% |
| Convolution, pooling and receptive-field derivations | 15% |
| CNN and transfer-learning design | 15% |
| Classification and class-wise evaluation | 15% |
| Detection and segmentation metrics | 15% |
| Robustness and dataset-shift experiment | 10% |
| Reproducible capstone and report | 15% |
| Provenance, ethics and reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%.

Strong submissions state tensor layout and units; derive convolution dimensions and parameter counts; justify architecture against data and compute; use an independent test set; report class-wise metrics; define box matching and IoU conventions; distinguish semantic and instance labels; and explain label-preserving augmentation. The capstone includes provenance, split manifest, reproducible code, uncertainty and limitations.

## Knowledge checks

1. Why can an HWC array be misread by a CHW model without an exception?
2. Why do deep-learning libraries commonly use cross-correlation in convolution APIs?
3. What changes when convolution stride increases from one to two?
4. Why is a random patch split unsafe for neighbouring satellite tiles?
5. How can high pixel accuracy coexist with low mean IoU?
6. Why is NMS not the same as training a better detector?
7. Why should an integer segmentation mask use nearest-neighbour interpolation?
8. What is the difference between feature extraction and fine-tuning?
9. Why does halving ViT patch width increase score entries sixteen-fold?
10. Give two conditions that should suspend operational model use.

## Practical examination

Given an image array, calculate its normalised value, one filter response and pooled output. Review a confusion matrix and mask, then explain which class-specific failures are hidden by an aggregate metric. A report claiming deployment readiness without independent evaluation and human review must be revised, regardless of aggregate mark.
