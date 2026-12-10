"""Small, explicit image operations for computer-vision teaching labs."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def _finite_array(values: object, name: str = "image") -> FloatArray:
    try:
        array = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if array.ndim not in {2, 3} or min(array.shape[:2]) < 1:
        raise ValueError(f"{name} must be a non-empty 2D or HWC 3D array")
    if array.ndim == 3 and array.shape[2] < 1:
        raise ValueError(f"{name} must contain at least one channel")
    if not np.isfinite(array).all():
        raise ValueError(f"{name} must contain only finite values")
    return np.array(array, dtype=float, copy=True)


def normalize_image(image: object, *, min_value: float = 0.0, max_value: float = 255.0) -> FloatArray:
    """Map pixels from an explicit input range to [0, 1]."""
    array = _finite_array(image)
    if not np.isfinite(min_value) or not np.isfinite(max_value) or max_value <= min_value:
        raise ValueError("max_value must be finite and greater than min_value")
    if np.any(array < min_value) or np.any(array > max_value):
        raise ValueError("pixel values must lie within the declared input range")
    return (array - min_value) / (max_value - min_value)


def rgb_to_grayscale(image: object) -> FloatArray:
    """Convert an RGB image to luminance with Rec. 709 coefficients."""
    array = _finite_array(image)
    if array.ndim != 3 or array.shape[2] != 3:
        raise ValueError("image must have shape (height, width, 3) in RGB order")
    return 0.2126 * array[..., 0] + 0.7152 * array[..., 1] + 0.0722 * array[..., 2]


def resize_nearest(image: object, output_shape: tuple[int, int]) -> FloatArray:
    """Resize a 2D or HWC image by nearest-neighbour sampling."""
    array = _finite_array(image)
    if (not isinstance(output_shape, tuple) or len(output_shape) != 2
            or any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in output_shape)):
        raise ValueError("output_shape must be a pair of positive integers")
    out_h, out_w = output_shape
    in_h, in_w = array.shape[:2]
    rows = np.minimum((np.arange(out_h) * in_h / out_h).astype(int), in_h - 1)
    cols = np.minimum((np.arange(out_w) * in_w / out_w).astype(int), in_w - 1)
    return array[rows[:, None], cols[None, :], ...].copy()


def horizontal_flip(image: object) -> FloatArray:
    """Return a left-right flipped copy of a 2D or HWC image."""
    return np.flip(_finite_array(image), axis=1).copy()


def conv2d(image: object, kernel: object, *, stride: int = 1, padding: str = "valid") -> FloatArray:
    """Apply one 2D cross-correlation filter to a grayscale or HWC image.

    Deep-learning libraries conventionally call this operation convolution,
    although the implementation does not reverse the spatial kernel indices.
    Kernel shape is (kernel_height, kernel_width) for grayscale input or
    (kernel_height, kernel_width, channels) for HWC input.
    """
    x = _finite_array(image)
    try:
        weights = np.asarray(kernel, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("kernel must be numeric") from exc
    if weights.ndim != 2 and not (x.ndim == 3 and weights.ndim == 3):
        raise ValueError("kernel must be 2D for grayscale or 3D for HWC input")
    if not np.isfinite(weights).all() or min(weights.shape[:2]) < 1:
        raise ValueError("kernel must be finite and non-empty")
    if x.ndim == 3 and (weights.ndim != 3 or weights.shape[2] != x.shape[2]):
        raise ValueError("kernel channel count must match the image")
    if x.ndim == 2 and weights.ndim != 2:
        raise ValueError("grayscale images require a 2D kernel")
    if isinstance(stride, bool) or not isinstance(stride, int) or stride <= 0:
        raise ValueError("stride must be a positive integer")
    if padding not in {"valid", "same"}:
        raise ValueError("padding must be 'valid' or 'same'")
    kh, kw = weights.shape[:2]
    if padding == "same":
        # SAME output dimensions are ceil(input / stride). Padding may be
        # asymmetric when the required total padding is odd.
        target_h = int(np.ceil(x.shape[0] / stride))
        target_w = int(np.ceil(x.shape[1] / stride))
        total_h = max((target_h - 1) * stride + kh - x.shape[0], 0)
        total_w = max((target_w - 1) * stride + kw - x.shape[1], 0)
        top, left = total_h // 2, total_w // 2
        bottom, right = total_h - top, total_w - left
        pad_width: list[tuple[int, int]] = [(top, bottom), (left, right)]
        if x.ndim == 3:
            pad_width.append((0, 0))
        x = np.pad(x, pad_width, mode="constant")
    out_h = (x.shape[0] - kh) // stride + 1
    out_w = (x.shape[1] - kw) // stride + 1
    if out_h <= 0 or out_w <= 0:
        raise ValueError("kernel is larger than the padded image")
    output = np.empty((out_h, out_w), dtype=float)
    for row in range(out_h):
        for col in range(out_w):
            patch = x[row * stride:row * stride + kh, col * stride:col * stride + kw, ...]
            output[row, col] = float(np.sum(patch * weights))
    return output


def max_pool2d(image: object, *, kernel_size: int = 2, stride: int | None = None) -> FloatArray:
    """Apply non-overlapping (by default) max pooling to 2D or HWC input."""
    x = _finite_array(image)
    step = kernel_size if stride is None else stride
    for value, name in ((kernel_size, "kernel_size"), (step, "stride")):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")
    out_h = (x.shape[0] - kernel_size) // step + 1
    out_w = (x.shape[1] - kernel_size) // step + 1
    if out_h <= 0 or out_w <= 0:
        raise ValueError("pooling window is larger than the image")
    shape = (out_h, out_w) + (() if x.ndim == 2 else (x.shape[2],))
    pooled = np.empty(shape, dtype=float)
    for row in range(out_h):
        for col in range(out_w):
            patch = x[row * step:row * step + kernel_size,
                      col * step:col * step + kernel_size, ...]
            pooled[row, col, ...] = np.max(patch, axis=(0, 1))
    return pooled


def image_to_patches(image: object, patch_size: int) -> FloatArray:
    """Split an HWC image into a row-major sequence of flattened patches."""
    x = _finite_array(image)
    if x.ndim != 3:
        raise ValueError("image must have shape (height, width, channels)")
    if isinstance(patch_size, bool) or not isinstance(patch_size, int) or patch_size <= 0:
        raise ValueError("patch_size must be a positive integer")
    height, width, channels = x.shape
    if height % patch_size or width % patch_size:
        raise ValueError("image height and width must be divisible by patch_size")
    grid = x.reshape(height // patch_size, patch_size, width // patch_size, patch_size, channels)
    patches = grid.transpose(0, 2, 1, 3, 4).reshape(-1, patch_size * patch_size * channels)
    return patches.copy()
