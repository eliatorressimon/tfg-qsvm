"""
Kernel cuántico de Havlíček et al. (2019) con el mapa ZZ de dos capas.

Convenciones (las de cuaderno_cuantica.tex y Qiskit):
  * el qubit q0 es el factor de la DERECHA del producto tensorial;
  * el índice k de la amplitud corresponde a la cadena z_{n-1} ... z_1 z_0,
    k = sum_j z_j 2^j;
  * la componente x[j] del dato (x_{j+1} en el texto) se codifica en el qubit q_j.

Mapa de características (Havlíček et al., Nature 567 (2019), pág. 209):
    |Phi(x)> = U(x) H^{(x)n} U(x) H^{(x)n} |0...0>,
    U(x) = exp( i * sum_S phi_S(x) prod_{j in S} Z_j ),
con phi_{j}(x) = x_j y phi_{j,k}(x) = (pi - x_j)(pi - x_k).

Kernel: K(x, z) = |<Phi(x)|Phi(z)>|^2 = tr(rho(x) rho(z)).
"""
import itertools
import numpy as np


def _signos(n):
    """Matriz (2^n, n) con s_j(k) = (-1)^{z_j}, autovalor de Z_j sobre |k>."""
    k = np.arange(2 ** n)
    bits = (k[:, None] >> np.arange(n)[None, :]) & 1      # bits[k, j] = z_j
    return 1 - 2 * bits


def fases_diagonal(x, signo=+1):
    """Fases theta_k(x) de U(x) = diag(exp(i*theta_k)) (signo=+1, Havlíček).

    Con signo=-1 se obtiene la convención de Qiskit (exp(-i ...)).
    Interacciones: todos los pares {j,k} (para n=2, solo el par {0,1}).
    """
    x = np.asarray(x, dtype=float)
    n = len(x)
    s = _signos(n)
    theta = s @ x                                         # sum_j x_j s_j
    for j, k in itertools.combinations(range(n), 2):
        theta = theta + (np.pi - x[j]) * (np.pi - x[k]) * s[:, j] * s[:, k]
    return signo * theta


def hadamard_n(n):
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    M = np.array([[1.0]])
    for _ in range(n):
        M = np.kron(M, H)
    return M


def estado(x, signo=+1, capas=2):
    """Vector de estado |Phi(x)> (array complejo de longitud 2^n)."""
    n = len(x)
    Hn = hadamard_n(n)
    psi = np.zeros(2 ** n, dtype=complex)
    psi[0] = 1.0
    D = np.exp(1j * fases_diagonal(x, signo))
    for _ in range(capas):
        psi = D * (Hn @ psi)
    return psi


def estados(X, **kw):
    return np.array([estado(x, **kw) for x in X])


def matriz_kernel(X, Z=None, **kw):
    """K[i, j] = |<Phi(X_i)|Phi(Z_j)>|^2 (exacto, por vector de estado)."""
    A = estados(X, **kw)
    B = A if Z is None else estados(Z, **kw)
    G = A.conj() @ B.T                                    # <Phi(x_i)|Phi(z_j)>
    return np.abs(G) ** 2


def densidad(x, **kw):
    psi = estado(x, **kw)
    return np.outer(psi, psi.conj())
