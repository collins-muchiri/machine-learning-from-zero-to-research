"""Computer-vision teaching utilities."""
from module15.data import make_bar_images
from module15.image_ops import (
    conv2d, horizontal_flip, image_to_patches, max_pool2d, normalize_image,
    resize_nearest, rgb_to_grayscale,
)
from module15.metrics import box_iou, mask_iou, mean_iou

__all__ = [
    "box_iou", "conv2d", "horizontal_flip", "image_to_patches", "make_bar_images",
    "mask_iou", "max_pool2d", "mean_iou", "normalize_image", "resize_nearest",
    "rgb_to_grayscale",
]
