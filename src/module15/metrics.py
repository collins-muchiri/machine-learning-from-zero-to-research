"""Evaluation measures for image classification, detection and segmentation."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]


def box_iou(box_a: object, box_b: object) -> float:
    """Compute intersection-over-union for [x_min, y_min, x_max, y_max] boxes."""
    try:
        a, b = np.asarray(box_a, dtype=float), np.asarray(box_b, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("boxes must be numeric") from exc
    if a.shape != (4,) or b.shape != (4,) or not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("each box must be a finite vector of four coordinates")
    if a[2] < a[0] or a[3] < a[1] or b[2] < b[0] or b[3] < b[1]:
        raise ValueError("box maximum coordinates must not be smaller than minimum coordinates")
    left, top = max(a[0], b[0]), max(a[1], b[1])
    right, bottom = min(a[2], b[2]), min(a[3], b[3])
    intersection = max(0.0, right - left) * max(0.0, bottom - top)
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    union = area_a + area_b - intersection
    return 1.0 if union == 0.0 else float(intersection / union)


def mask_iou(mask_true: object, mask_pred: object) -> float:
    """Compute binary mask IoU; two empty masks are defined to have IoU 1."""
    raw_true, raw_pred = np.asarray(mask_true), np.asarray(mask_pred)
    if raw_true.shape != raw_pred.shape or raw_true.ndim < 1 or raw_true.size == 0:
        raise ValueError("masks must have the same non-empty shape")
    if (np.issubdtype(raw_true.dtype, np.number) and not np.isfinite(raw_true).all()) or (
        np.issubdtype(raw_pred.dtype, np.number) and not np.isfinite(raw_pred).all()
    ):
        raise ValueError("masks must contain only finite values")
    true, pred = raw_true.astype(bool), raw_pred.astype(bool)
    intersection = np.logical_and(true, pred).sum()
    union = np.logical_or(true, pred).sum()
    return 1.0 if union == 0 else float(intersection / union)


def mean_iou(y_true: object, y_pred: object, *, n_classes: int, ignore_empty: bool = True) -> float:
    """Compute mean per-class IoU from integer segmentation labels."""
    true, pred = np.asarray(y_true), np.asarray(y_pred)
    if true.shape != pred.shape or true.size == 0:
        raise ValueError("label arrays must have the same non-empty shape")
    if isinstance(n_classes, bool) or not isinstance(n_classes, int) or n_classes < 2:
        raise ValueError("n_classes must be an integer of at least two")
    if not np.issubdtype(true.dtype, np.integer) or not np.issubdtype(pred.dtype, np.integer):
        raise ValueError("segmentation labels must be integers")
    if np.any(true < 0) or np.any(pred < 0) or np.any(true >= n_classes) or np.any(pred >= n_classes):
        raise ValueError("segmentation labels must be in [0, n_classes)")
    confusion_flat = np.bincount(n_classes * true.ravel() + pred.ravel(), minlength=n_classes**2)
    confusion = confusion_flat.reshape(n_classes, n_classes)
    intersection = np.diag(confusion).astype(float)
    union = confusion.sum(axis=0) + confusion.sum(axis=1) - intersection
    present = union > 0
    if not ignore_empty:
        present[:] = True
    scores = np.divide(intersection, union, out=np.zeros_like(intersection), where=union > 0)
    return float(scores[present].mean())
