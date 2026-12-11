"""Inspectable generative-modelling utilities for Module 17."""

from .autoregressive import CategoricalAutoregressiveModel
from .data import sample_two_component_mixture
from .diffusion import (
    cosine_beta_schedule, ddpm_reverse_mean, ddpm_reverse_step,
    forward_diffusion_sample, linear_beta_schedule, predict_clean_from_noise,
)
from .evaluation import rbf_mmd_squared, sliced_wasserstein_distance
from .flows import AffineCoupling2D
from .objectives import (
    categorical_nll, gan_discriminator_loss, gan_generator_nonsaturating_loss, vae_elbo,
)
from .vae import diagonal_gaussian_kl, diagonal_gaussian_log_prob, reparameterize

__all__ = [
    "AffineCoupling2D", "CategoricalAutoregressiveModel", "categorical_nll",
    "cosine_beta_schedule", "ddpm_reverse_mean", "ddpm_reverse_step",
    "diagonal_gaussian_kl", "diagonal_gaussian_log_prob", "forward_diffusion_sample",
    "gan_discriminator_loss", "gan_generator_nonsaturating_loss", "linear_beta_schedule",
    "predict_clean_from_noise", "rbf_mmd_squared", "reparameterize",
    "sample_two_component_mixture", "sliced_wasserstein_distance", "vae_elbo",
]
