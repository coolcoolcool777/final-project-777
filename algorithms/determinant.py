# Aidana(Algorithm Developer & Integration Lead)
"""Determinant of a square matrix by row reduction, O(n^3)."""

from fractions import Fraction

from .matrix_operations import validate_matrix


def determinant(matrix):
    # finds det(A) by making it upper triangular and multiplying the diagonal (flips sign on row swap)
    a=validate_matrix(matrix)
    size=len(a)
    if len(a[0])!=size:
        raise ValueError(
            f"Determinant needs a square matrix, got {size}x{len(a[0])}."
        )

    result=Fraction(1)
    for column in range(size):
        pivot=next((r for r in range(column, size) if a[r][column] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot!=column:
            a[column],a[pivot]=a[pivot],a[column]
            result=-result

        result*=a[column][column]
        for r in range(column + 1, size):
            factor=a[r][column] /a[column][column]
            for c in range(column, size):
                a[r][c]-=factor*a[column][c]
    return result