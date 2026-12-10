import numpy as np
import pytest

from module15 import (
    box_iou, conv2d, horizontal_flip, image_to_patches, make_bar_images, mask_iou,
    max_pool2d, mean_iou, normalize_image, resize_nearest, rgb_to_grayscale,
)


def test_synthetic_images_are_reproducible_and_valid():
    first = make_bar_images(80, random_state=3)
    second = make_bar_images(80, random_state=3)
    np.testing.assert_array_equal(first[0], second[0])
    np.testing.assert_array_equal(first[1], second[1])
    assert first[0].shape == (80, 16, 16, 1)
    assert set(np.unique(first[1])) == {0, 1}
    assert first[0].min() >= 0 and first[0].max() <= 1


def test_image_preprocessing_and_colour_conversion():
    np.testing.assert_allclose(normalize_image([[0, 127.5, 255]]), [[0, 0.5, 1]])
    rgb = np.array([[[255.0, 0.0, 0.0]]])
    np.testing.assert_allclose(rgb_to_grayscale(rgb), [[54.213]], atol=1e-3)
    assert resize_nearest(np.arange(4).reshape(2, 2), (4, 4)).shape == (4, 4)
    np.testing.assert_array_equal(horizontal_flip([[1, 2]]), [[2, 1]])


def test_cross_correlation_and_pooling_values():
    image = np.arange(1, 10, dtype=float).reshape(3, 3)
    np.testing.assert_allclose(conv2d(image, np.ones((2, 2))), [[12, 16], [24, 28]])
    np.testing.assert_allclose(max_pool2d(image, kernel_size=2), [[5]])
    assert conv2d(image, np.ones((3, 3)), stride=2, padding="same").shape == (2, 2)


def test_patchification_and_spatial_shape():
    image = np.arange(4 * 4, dtype=float).reshape(4, 4, 1)
    patches = image_to_patches(image, 2)
    assert patches.shape == (4, 4)
    np.testing.assert_array_equal(patches[0], [0, 1, 4, 5])


def test_vision_metrics():
    assert box_iou([0, 0, 2, 2], [1, 1, 3, 3]) == pytest.approx(1 / 7)
    assert mask_iou([[1, 0], [0, 1]], [[1, 1], [0, 0]]) == pytest.approx(1 / 3)
    assert mean_iou(np.array([0, 0, 1, 1]), np.array([0, 1, 1, 1]), n_classes=2) == pytest.approx(7 / 12)
    assert mask_iou(np.zeros((2, 2)), np.zeros((2, 2))) == 1.0


def test_invalid_image_inputs_raise_helpful_errors():
    with pytest.raises(ValueError):
        normalize_image([[300]])
    with pytest.raises(ValueError):
        rgb_to_grayscale(np.zeros((2, 2)))
    with pytest.raises(ValueError):
        conv2d(np.ones((2, 2)), np.ones((3, 3)))
    with pytest.raises(ValueError):
        image_to_patches(np.ones((3, 4, 1)), 2)
    with pytest.raises(ValueError):
        make_bar_images(10)
