import numpy as np
from kernel_zz import _signos, hadamard_n

def fases_lineal(x, signo=+1):
    """Fases theta_k(x) de U(x) = diag(exp(i*theta_k)) (signo=+1, Havlíček).

    Con signo=-1 se obtiene la convención de Qiskit (exp(-i ...)).
    Interacciones: solo pares vecinos (j, j+1), como Sipakov y Qiskit con entanglement='linear'.
    """
    x = np.asarray(x, dtype=float)
    n = len(x)
    s = _signos(n)
    theta = s @ x                                         # sum_j x_j s_j
    for j in range(n-1):
        k = j + 1
        theta = theta + (np.pi - x[j]) * (np.pi - x[k]) * s[:, j] * s[:, k]
    return signo * theta

def estado_lineal(x, signo=+1, capas=2):
    """Vector de estado |Phi(x)> (array complejo de longitud 2^n)."""
    n = len(x)
    Hn = hadamard_n(n)
    psi = np.zeros(2 ** n, dtype=complex)
    psi[0] = 1.0
    D = np.exp(1j * fases_lineal(x, signo))
    for _ in range(capas):
        psi = D * (Hn @ psi)
    return psi

def matriz_kernel_lineal(X):
    """K[i, j] = |<Phi(X_i)|Phi(X_j)>|^2 (exacto, por vector de estado, con pares vecinos)."""
    A = np.array([estado_lineal(x) for x in X])
    G = A.conj() @ A.T                                    # <Phi(x_i)|Phi(x_j)>
    return np.abs(G) ** 2