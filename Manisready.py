import numpy as np
import sympy as sp

A = sp.Matrix([[1, 6], [1, 7]])
eigenvals = A.eigenvals()
print("Exact eigenvalues:", eigenvals)

evals_float = [complex(k).real for k in eigenvals.keys()]
print("Approximate eigenvalues:", evals_float)
