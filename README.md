Mathematical Python Library (Linear Algebra)
A console program that does four matrix calculations. It uses only Python and its Standard Library.
Online project link: [paste your link here]

Team
Student	Role	Work
Student Diyana	Algorithm Developer	Matrix addition and multiplication,tests
Student Kamila	Algorithm Developer	Gaussian elimination,inverse,tests
Student Aidana	Algorithm Developer & Integration Lead	,Determinant, menu, tests
The Four Algorithms

1. Addition and multiplication

Addition: add numbers in the same position: C[i][j] = A[i][j] + B[i][j]. Both matrices must be the same size.
Multiplication: row of A times column of B: C[i][j] = Σk A[i][k] × B[k][j]. Columns of A must equal rows of B.

2. Gaussian elimination (solves Ax = b)

Make zeros below each pivot (the number used to clear a column).
Solve from the bottom row upwards.

The result is one solution, no solution (such as 0 = 1), or infinitely many solutions (some variables are free).

3. Determinant (square matrices only) Make zeros below the diagonal, then multiply the diagonal numbers. Each row swap changes the sign: det(A) = (-1)^swaps × product of the diagonal.

4. Inverse (square matrices only) Write [A | I], where I is the identity matrix. Use row operations until the left side becomes I: [I | A⁻¹]. If det(A) = 0, there is no inverse.
 How to Run

Open a terminal in the Mathematical_Library folder:

bash
python main.py                    # the program
python tests/tests.py   # the 6 tests


Repository Structure
FINAAAAAAAAAL
|
|
├── README.md
├── main.py
├── algorithms/
│   ├── __init__.py
│   ├── matrix_operations.py
│   ├── gaussian_elimination.py
│   ├── determinant.py
│   └── matrix_inverse.py
└── tests/
    └── tests.py
