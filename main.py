#Aidana/Kamila/Diyana
#Interactive console application
"""Menu-driven console program for the four linear algebra algorithms."""

from algorithms import (
    add_matrices,
    determinant,
    inverse_matrix,
    multiply_matrices,
    solve_linear_system,
    to_fraction,
)

MAX_SIZE=10
CANCEL_WORD="q"

class Cancelled(Exception):
    #Raised when the user types 'q' to go back to the main menu
    pass
def read_text(prompt):
    # reads one line of input, strips spaces, and raises Cancelled if user types 'q'
    text=input(prompt).strip()
    if text.lower()==CANCEL_WORD:
        raise Cancelled
    return text

def read_size(prompt):
    #keeps asking until the user enters a valid integer from 1 to MAX_SIZE
    while True:
        try:
            size=int(read_text(prompt))
        except ValueError:
            print("Error:enter a whole number.")
            continue
        if 1<=size<=MAX_SIZE:
            return size
        print(f"Error:the size must be between 1 and {MAX_SIZE}.")


def read_row(prompt, length):
    # keeps asking until the user enters `length` valid numbers (splits by spaces/commas, converts to Fraction).
    while True:
        items=read_text(prompt).replace(",", " ").split()
        if len(items)!=length:
            print(f"Error:expected {length} value(s), got {len(items)}.")
            continue
        try:
            return [to_fraction(item) for item in items]
        except ValueError as error:
            print(f"Error:{error}")


def read_dimensions(name):
    # asks for the matrix dimensions and returns (rows, columns)
    rows=read_size(f"Number of rows of {name}: ")
    col=read_size(f"Number of columns of {name}: ")
    return rows,col

def read_matrix(name, rows, col):
    #reads a matrix row by row using read_row and returns it as Fraction rows
    print(f"Enter {name} ({rows}x{col}), {col} value(s) per row:")
    return [read_row(f" Row {i + 1}: ",col) for i in range(rows)]


def format_matrix(matrix):
    #formats matrix rows with right-aligned columns as neat bracketed text
    cells=[[str(value) for value in row] for row in matrix]
    widths=[max(len(row[c]) for row in cells) for c in range(len(cells[0]))]
    return "\n".join(
        "[ " + "  ".join(v.rjust(w) for v, w in zip(row, widths)) + " ]"
        for row in cells
    )


def format_vector(vector):
    #formats a vector as a single line like "(1, -1/2, 3)" by joining values with commas
    return "(" + ", ".join(str(value) for value in vector) + ")"


def run_matrix_operations():
   #menu option 1: picks add/multiply, checks dimensions first, then computes and prints
    print("\n1) Addition (A + B)\n2) Multiplication (A x B)")
    choice=read_text("Choose 1 or 2: ")
    while choice not in ("1", "2"):
        choice=read_text("  Error: choose 1 or 2: ")

    rows_a, col_a=read_dimensions("Matrix A")
    rows_b, col_b=read_dimensions("Matrix B")

    if choice=="1" and (rows_a,col_a)!=(rows_b,col_b):
        raise ValueError("Addition needs two matrices of the same size.")
    if choice=="2" and col_a!=rows_b:
        raise ValueError("Multiplication needs columns of A = rows of B.")

    matrix_a=read_matrix("Matrix A",rows_a,col_a)
    matrix_b=read_matrix("Matrix B",rows_b,col_b)
    operation=add_matrices if choice == "1" else multiply_matrices
    print("\nResult:")
    print(format_matrix(operation(matrix_a, matrix_b)))

def run_gaussian_elimination():
    """menu option 2: reads A and b, solves Ax = b, 
    and prints unique, infinite, or no-solution result.
    """
    rows=read_size("Number of equations: ")
    col=read_size("Number of unknowns: ")
    matrix=read_matrix("Matrix A", rows, col)
    const=read_row(f"Enter vector b ({rows} values on one line): ", rows)
    res=solve_linear_system(matrix, const)

    print("\nRow echelon form of [A|b]:")
    print(format_matrix(res["echelon"]))

    if res["type"]=="none":
        print("\nNO SOLUTION: the system is inconsistent.")
    elif res["type"] == "unique":
        print("\nUNIQUE SOLUTION:")
        for i, value in enumerate(res["solution"], start=1):
            print(f"  x{i} = {value}")
    else:
        free=res["free_variables"]
        print("\nINFINITELY MANY SOLUTIONS:")
        print("x = " + format_vector(res["solution"]))
        for number, vector in enumerate(res["direction_vectors"], start=1):
            print(f"    + t{number} * {format_vector(vector)}")
        for number, index in enumerate(free, start=1):
            print(f"where t{number} = x{index + 1} is any real number.")


def read_square_matrix():
    # reads a square matrix; rejects non-square sizes before asking for elements
    rows,col=read_dimensions("Matrix A")
    if rows!=col:
        raise ValueError(f"A square matrix is required, got {rows}x{col}.")
    return read_matrix("Matrix A", rows, col)


def run_determinant():
    #menu option 3: reads a square matrix and prints det(A).
    value=determinant(read_square_matrix())
    print(f"\ndet(A) = {value}")
    if value==0:
        print("The matrix is singular (it has no inverse).")


def run_inverse():
    '''menu option 4: reads a square matrix and prints its inverse
    reports ValueError from main() if singular'''
    inverse=inverse_matrix(read_square_matrix())
    print("\nInverse of A:")
    print(format_matrix(inverse))

def main():
    #runs the menu loop until Exit, catching errors so invalid input doesn't crash
    actions={
        "1":run_matrix_operations,
        "2":run_gaussian_elimination,
        "3":run_determinant,
        "4":run_inverse,
    }
    line="="*40
    while True:
        print(f"\n{line}\nMATHEMATICAL PYTHON LIBRARY\n{line}")
        print("1. Run Matrix Addition & Multiplication")
        print("2. Run Gaussian Elimination")
        print("3. Run Matrix Determinant")
        print("4. Run Matrix Inverse")
        print("5. Exit")
        try:
            choice=input("Choose an option (1-5): ").strip()
            if choice=="5":
                break
            if choice not in actions:
                print("Error: please choose a number from 1 to 5.")
                continue
            print("(Type 'q' at any prompt to return to the menu.)")
            print("(Numbers may be integers, decimals or fractions like 1/3.)")
            actions[choice]()
        except Cancelled:
            print("Returning to the main menu.")
        except ValueError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Goodbye!")

if __name__ == "__main__":
    main()
