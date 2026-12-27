
#Diyana(Algorithm Developer)
#Algorithm 1:Matrix Addition and Matrix Multiplication
# Also holds the number/matrix validation shared by all modules.
# Exact Fraction-based matrix addition, multiplication, and validation for row-list matrices like [[1, 2], [3, 4]].

from fractions import Fraction

MAX_NUMBER_LEN=30
MAX_EXP=100


def to_fraction(value):
    #converts int, float, Fraction, or numeric text to an exact Fraction;
    #rejects bools, huge/invalid input, and zero denominators.
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError(f"'{value}' is not a number.")
    if isinstance(value, int):
        return Fraction(value)

    text=str(value).strip().lower()
    if len(text)>MAX_NUMBER_LEN:
        raise ValueError("Number is too long.")
    try:
        # A huge exponent such as 1e999999999 would freeze the program.
        if "e" in text and abs(int(text.split("e", 1)[1]))>MAX_EXP:
            raise ValueError("Exponent is too large.")
        return Fraction(text)
    except ZeroDivisionError:
        raise ValueError(f"Division by zero in '{text}'.") from None
    except ValueError as error:
        if str(error) == "Exponent is too large.":
            raise
        raise ValueError(f"'{text}' is not a valid number.") from None


def validate_matrix(matrix, name="Matrix"):
    #validates matrix (non-empty, even rows, valid numbers) and returns a copy with Fraction entries.
    if not isinstance(matrix, list) or not matrix:
        raise ValueError(f"{name} must be a non-empty list of rows.")
    if not all(isinstance(row, list) and row for row in matrix):
        raise ValueError(f"{name} must contain only non-empty rows.")
    column_count = len(matrix[0])
    if any(len(row) != column_count for row in matrix):
        raise ValueError(f"All rows of {name} must have the same length.")
    return [[to_fraction(value) for value in row] for row in matrix]


def add_matrices(matrix_a, matrix_b):
    """adds two same-size matrices element by element (C[i][j] = A[i][j] + B[i][j]); 
       returns Fraction matrix or raises ValueError.
    """
    a=validate_matrix(matrix_a,"Matrix A")
    b=validate_matrix(matrix_b,"Matrix B")
    if len(a)!=len(b) or len(a[0])!=len(b[0]):
        raise ValueError(
            f"Dimension mismatch: cannot add {len(a)}x{len(a[0])} "
            f"and {len(b)}x{len(b[0])} matrices."
        )
    return [
        [a[i][j]+b[i][j] for j in range(len(a[0]))]
        for i in range(len(a))
    ]


def multiply_matrices(matrix_a, matrix_b):
    """multiplies A (m x n) by B (n x p) by summing A[i][k] * B[k][j]; 
       returns Fraction matrix or raises ValueError.
    """
    a=validate_matrix(matrix_a, "Matrix A")
    b=validate_matrix(matrix_b, "Matrix B")
    if len(a[0])!=len(b):
        raise ValueError(
            f"Dimension mismatch: A has {len(a[0])} columns "
            f"but B has {len(b)} rows."
        )
    product=[]
    for i in range(len(a)):
        product_row=[]
        for j in range(len(b[0])):
            total=Fraction(0)
            for k in range(len(b)):
                total +=a[i][k] * b[k][j]
            product_row.append(total)
        product.append(product_row)
    return product