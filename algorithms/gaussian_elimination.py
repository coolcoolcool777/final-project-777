#Kamila(Algorithm Developer)
"""Solve linear systems with Gaussian elimination and back substitution."""
from fractions import Fraction

from .matrix_operations import to_fraction, validate_matrix

def forward_elimination(augmented, variable_count):
    # row echelon form, swaps pivot up and clears below
    pivot_col=[]
    pivot_row=0
    row_count=len(augmented)

    for col in range(variable_count):
        if pivot_row==row_count:
            break
        found=None
        for r in range(pivot_row, row_count):
            if augmented[r][col]!= 0:
                found=r
                break
        if found is None:
            continue  # No pivot here, so this is a free variable.
        augmented[pivot_row],augmented[found]=augmented[found],augmented[pivot_row]

        for r in range(pivot_row + 1,row_count):
            factor=augmented[r][col]/augmented[pivot_row][col]
            for c in range(col,variable_count + 1):
                augmented[r][c] -=factor * augmented[pivot_row][c]

        pivot_col.append(col)
        pivot_row += 1

    return pivot_col


def back_substitution(echelon,pivot_col,solution,use_const=True):
# solves for the pivot variables from the bottom row up.
# uses b values if use_const=True (Ax=b), or 0 if False (Ax=0).
    res=solution[:]
    for row in range(len(pivot_col) - 1, -1, -1):
        pivot=pivot_col[row]
        total=echelon[row][-1] if use_const else Fraction(0)
        for column in range(pivot + 1,len(res)):
            total -=echelon[row][column]*res[column]
        res[pivot]=total/echelon[row][pivot]
    return res


def solve_linear_system(coeff, const):
# solves Ax = b; checks inconsistency, gets solution + free/nullspace directions.
    a=validate_matrix(coeff, "Matrix A")
    if not isinstance(const, list) or len(const)!=len(a):
        raise ValueError(f"Vector b must contain exactly {len(a)} values.")
    b=[to_fraction(value) for value in const]

    variable_count=len(a[0])
    augmented=[row + [b[i]] for i, row in enumerate(a)]
    pivot_col=forward_elimination(augmented, variable_count)

    res={
        "type":"none",
        "solution":None,
        "free_variables":[],
        "direction_vectors":[],
        "echelon":augmented,
    }

    # Rows below the last pivot have only zero coefficients
    if any(row[-1] != 0 for row in augmented[len(pivot_col):]):
        return res

    free_variables=[c for c in range(variable_count) if c not in pivot_col]
    zeros=[Fraction(0)]*variable_count
    res["solution"]=back_substitution(augmented, pivot_col, zeros)
    res["free_variables"]=free_variables
    res["type"]="infinite" if free_variables else "unique"

    for free in free_variables:
        start=zeros[:]
        start[free]=Fraction(1)
        res["direction_vectors"].append(
            back_substitution(augmented, pivot_col, start, use_const=False)
        )
    return res