#Aidana/Kamila/Diyana
#TESTS
import os
import sys
from fractions import Fraction as F

# Make the project folder importable from any working directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms import (  
    add_matrices,
    determinant,
    inverse_matrix,
    multiply_matrices,
    solve_linear_system,
)


def readable(value):
    #Turn a result into readable text.
    if isinstance(value, list):
        return "[" + ", ".join(readable(item) for item in value) + "]"
    if isinstance(value, dict):
        return ", ".join(f"{k}={readable(v)}" for k, v in value.items())
    return str(value)


def summary(result):
    #Pick the parts of a solver result that the tests compare.
    return {key: result[key] for key in ("type", "solution", "direction_vectors")}


def run_test(number, title, input_data, expected, operation, explanation):
    #Run one test case and print its report.
    try:
        actual=operation()
    except ValueError as error:
        actual=f"ValueError: {error}"
    except Exception as error:  # Any other error is a failure.
        actual=f"Unexpected {type(error).__name__}: {error}"

    passed=actual==expected
    print(f"\nTest {number}: {title}")
    print(f"  Input Data     : {input_data}")
    print(f"  Expected Result: {readable(expected)}")
    print(f"  Actual Output  : {readable(actual)}")
    print(f"  Status         : {'PASS' if passed else 'FAIL'}")
    print(f"  Explanation    : {explanation}")
    return passed


def main():
    #Run all test cases.
    results = []

    results.append(run_test(
        1, "Matrix addition",
        "A = [[1,2],[3,4]], B = [[5,6],[7,8]]",
        [[6, 8], [10, 12]],
        lambda: add_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]]),
        "Each element is added to the element in the same position.",
    ))

    results.append(run_test(
        2, "Matrix multiplication (2x3 by 3x2)",
        "A = [[1,2,3],[4,5,6]], B = [[7,8],[9,10],[11,12]]",
        [[58, 64], [139, 154]],
        lambda: multiply_matrices(
            [[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]
        ),
        "For example, C11 = 1*7 + 2*9 + 3*11 = 58.",
    ))

    results.append(run_test(
        3, "Gaussian elimination, unique solution",
        "2x+y-z=8, -3x-y+2z=-11, -2x+y+2z=-3",
        {"type": "unique", "solution": [2, 3, -1], "direction_vectors": []},
        lambda: summary(solve_linear_system(
            [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], [8, -11, -3]
        )),
        "Substituting x=2, y=3, z=-1 satisfies all three equations.",
    ))

    results.append(run_test(
        4, "Gaussian elimination, infinitely many solutions",
        "x+y+z=6, 2x+2y+2z=12",
        {
            "type": "infinite",
            "solution": [6, 0, 0],
            "direction_vectors": [[-1, 1, 0], [-1, 0, 1]],
        },
        lambda: summary(solve_linear_system([[1, 1, 1], [2, 2, 2]], [6, 12])),
        "Equation 2 is twice equation 1, so y and z are free.",
    ))

    results.append(run_test(
        5, "Determinant that needs a row swap",
        "A = [[0,2,1],[3,-1,4],[1,0,2]]",
        -3,
        lambda: determinant([[0, 2, 1], [3, -1, 4], [1, 0, 2]]),
        "Cofactors on row 1: 0 - 2*(6-4) + 1*(0+1) = -3.",
    ))

    results.append(run_test(
        6, "Matrix inverse",
        "A = [[4,7],[2,6]]",
        [[F(3, 5), F(-7, 10)], [F(-1, 5), F(2, 5)]],
        lambda: inverse_matrix([[4, 7], [2, 6]]),
        "det = 10, so A^-1 = (1/10)[[6,-7],[-2,4]]. Exact, no rounding.",
    ))


    print(f"\n{'=' * 40}\n{sum(results)}/{len(results)} tests passed.")
    return all(results)


if __name__ == "__main__":
    if not main():
        sys.exit(1)
