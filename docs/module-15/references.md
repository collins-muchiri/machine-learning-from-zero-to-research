# Module 15 references and source map

These sources support the mathematical, computer-vision and framework material. Consult the documentation matching the installed library version before using a version-specific API.

## Core computer-vision foundations

1. Goodfellow, I., Bengio, Y. and Courville, A. (2016). *Deep Learning*. MIT Press. [Online book](https://www.deeplearningbook.org/). Background on convolutional networks and optimisation.
2. LeCun, Y., Bottou, L., Bengio, Y. and Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86(11). Foundational convolutional learning example.
3. He, K., Zhang, X., Ren, S. and Sun, J. (2016). Deep residual learning for image recognition. [CVPR paper](https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html).
4. Tan, M. and Le, Q. (2019). EfficientNet: Rethinking model scaling for convolutional neural networks. [ICML paper](https://proceedings.mlr.press/v97/tan19a.html).
5. Dosovitskiy, A. et al. (2021). An image is worth 16×16 words: Transformers for image recognition at scale. [arXiv:2010.11929](https://arxiv.org/abs/2010.11929).

## Official technical documentation

6. PyTorch, [Conv2d](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html), for cross-correlation, input layout and output dimensions.
7. PyTorch, [pooling layers](https://docs.pytorch.org/docs/stable/nn.html#pooling-layers), for pooling operation conventions.
8. Torchvision, [model documentation](https://docs.pytorch.org/vision/stable/models.html), for available model families and checkpoint-specific preprocessing.
9. NumPy, [array manipulation routines](https://numpy.org/doc/stable/reference/routines.array-manipulation.html), for array shape and transformation concepts.

## Earth-observation data and rights

10. European Commission, [Copernicus Sentinel Data legal notice](https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice).
11. Copernicus Data Space, [terms and conditions](https://dataspace.copernicus.eu/terms-and-conditions).

Imagery access terms do not automatically settle rights for third-party labels, derived products or portal materials. Verify each component separately. Synthetic bar images in this repository are generated teaching fixtures and have no third-party image licence.

## Lesson-to-source map

| Lessons | Main sources |
|---|---|
| 1: image arrays, channels and preprocessing | NumPy array documentation; Copernicus metadata and data notice |
| 2: convolution, stride, padding and pooling | Goodfellow et al.; PyTorch Conv2d and pooling documentation |
| 3: CNN architecture, parameter sharing and receptive fields | Goodfellow et al.; He et al.; Tan & Le |
| 4: transfer learning and fine-tuning | Torchvision model documentation; checkpoint-specific model cards and licences |
| 5: image classification and cross-entropy | Goodfellow et al.; PyTorch classification documentation |
| 6: detection, box IoU and NMS | Detection framework documentation and declared evaluation protocols |
| 7: semantic and instance segmentation | Segmentation evaluation literature and the course metric definitions |
| 8: augmentation and robustness | Goodfellow et al.; source-domain and task-specific validation design |
| 9: vision transformers and patch attention | Dosovitskiy et al. |
| 10: spatial evaluation, dataset shift and responsible use | Copernicus data documentation; course research and responsible-use standards |

## Interpretation notes

The course's NumPy operations are transparent teaching utilities, not a complete production vision system. The patch notebook demonstrates image-to-token conversion; it does not train a vision transformer. The box IoU helper does not implement non-maximum suppression or a full detection benchmark. Synthetic image performance demonstrates software behaviour only. External imagery, annotations, derived products and pretrained checkpoints require separate provenance, licence, split and validity checks.
