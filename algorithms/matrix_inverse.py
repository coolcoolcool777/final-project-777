# Kamila(Algorithm Developer & Integration Lead)
# Matrix Inverse (Gauss-Jordan elimination)
"""Inverse of a square matrix by Gauss-Jordan elimination."""

from fractions import Fraction

from .matrix_operations import validate_matrix

def inverse_matrix(matrix):
    # finds A^-1 using Gauss-Jordan on [A|I] (turns left side into I, right side becomes A^-1)
    a=validate_matrix(matrix)
    size=len(a)
    if len(a[0])!=size:
        raise ValueError(f"Inverse needs a square matrix, got {size}x{len(a[0])}.")

    augm=[
        row+[Fraction(int(i==j)) for j in range(size)]
        for i, row in enumerate(a)
    ]

    for col in range(size):
        pivot=next(
            (r for r in range(col, size) if augm[r][col] != 0), None
        )
        if pivot is None:
            raise ValueError(
                "Matrix is singular (determinant = 0), so it has no inverse."
            )
        augm[col],augm[pivot]=augm[pivot],augm[col]

        pivot_value=augm[col][col]
        augm[col]=[value/pivot_value for value in augm[col]]

        for r in range(size):
            if r != col:
                factor = augm[r][col]
                augm[r] = [
                    value - factor * pivot_entry
                    for value, pivot_entry in zip(augm[r], augm[col])
                ]

    return [row[size:] for row in augm]