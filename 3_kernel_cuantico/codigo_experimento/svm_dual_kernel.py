"""
SVM de margen suave resuelta por la vía dual con un kernel precalculado.

Es la generalización de svm/svm_dual.py del repositorio: en lugar de la matriz
de Gram lineal X X^T se recibe una matriz de kernel K cualquiera (por ejemplo,
la del kernel cuántico, exacta o estimada con disparos) y se añade la cota
superior alpha_i <= C del margen suave.

Problema dual (Havlíček et al., suplemento, ecs. (10)-(12)):
    max_alpha  sum_i alpha_i - 1/2 sum_{i,j} alpha_i alpha_j y_i y_j K_ij
    s.a.       sum_i alpha_i y_i = 0,   0 <= alpha_i <= C.
Se resuelve como  min 1/2 a^T Q a - 1^T a  con  Q = diag(y) K diag(y),  con
el método SLSQP de scipy.
"""
import numpy as np
from scipy.optimize import minimize


class SVMDual:
    def __init__(self, C=1e6, tol_sv=1e-6):
        self.C = C
        self.tol_sv = tol_sv

    def fit(self, K, y):
        y = np.asarray(y, dtype=float)
        m = len(y)
        Q = np.outer(y, y) * K

        def objetivo(a):
            return 0.5 * a @ Q @ a - a.sum()

        def gradiente(a):
            return Q @ a - np.ones(m)

        restricciones = [{'type': 'eq', 'fun': lambda a: a @ y, 'jac': lambda a: y}]
        cotas = [(0.0, self.C)] * m
        res = minimize(objetivo, np.zeros(m), jac=gradiente, bounds=cotas,
                       constraints=restricciones, method='SLSQP',
                       options={'maxiter': 2000, 'ftol': 1e-14})
        a = res.x
        a[a < self.tol_sv] = 0.0
        self.exito = res.success
        self.alpha = a
        self.y = y
        self.sv = np.where(a > 0)[0]
        # Sesgo: KKT para los vectores de soporte "libres" (0 < alpha_i < C):
        # y_s (sum_i alpha_i y_i K_is + b) = 1  =>  b = y_s - sum_i alpha_i y_i K_is
        libres = np.where((a > 0) & (a < self.C * (1 - 1e-6)))[0]
        if len(libres) == 0:
            libres = self.sv
        self.b = np.mean(y[libres] - K[libres] @ (a * y))
        return self

    def decision(self, K_prueba):
        """K_prueba[t, i] = K(s_t, x_i). Devuelve sum_i alpha_i y_i K(x_i, s_t) + b."""
        return K_prueba @ (self.alpha * self.y) + self.b

    def predict(self, K_prueba):
        return np.where(self.decision(K_prueba) >= 0, 1, -1)
