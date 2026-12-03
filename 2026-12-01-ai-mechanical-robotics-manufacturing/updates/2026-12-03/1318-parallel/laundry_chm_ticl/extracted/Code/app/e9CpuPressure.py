"""Direct factorization of the outlet-connected E9 pressure matrix."""
import numpy as np


def pressure_solver(matrix, factorized):
    try:
        from cvxopt import cholmod, matrix as dense, spmatrix
    except ImportError:
        return factorized(matrix)
    coo = matrix.tocoo()
    operator = spmatrix(coo.data, coo.row.astype(np.int64), coo.col.astype(np.int64), size=matrix.shape)
    try:
        factor = cholmod.symbolic(operator)
        cholmod.numeric(operator, factor)
    except ArithmeticError:
        return factorized(matrix)

    def solve(rhs):
        answer = dense(rhs)
        cholmod.solve(factor, answer)
        return np.asarray(answer).reshape(-1)

    return solve
