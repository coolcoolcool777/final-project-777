# Aidana (Integration Lead)
# Package initialisation
"""Pure Python linear algebra algorithms."""

from .determinant import determinant
from .gaussian_elimination import solve_linear_system
from .matrix_inverse import inverse_matrix
from .matrix_operations import (
    add_matrices,
    multiply_matrices,
    to_fraction,
    validate_matrix,
)

__all__ = [
    "add_matrices",
    "multiply_matrices",
    "solve_linear_system",
    "determinant",
    "inverse_matrix",
    "to_fraction",
    "validate_matrix",
]