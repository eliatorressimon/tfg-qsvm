"""
Comprobaciones numéricas de los ejemplos y cuentas del capítulo «Kernels cuánticos»
(las del experimento de la sección 5 están en experimento.py).

Ejecutar desde esta carpeta:   python comprobaciones_ejemplos.py
Requiere numpy; la última comprobación necesita además qiskit 2.x.
"""
import numpy as np
from kernel_zz import estado, fases_diagonal, matriz_kernel, hadamard_n

np.set_printoptions(precision=4, suppress=True)


def titulo(t):
    print('\n' + '=' * 70 + '\n' + t + '\n' + '=' * 70)


# ---------------------------------------------------------------------
titulo('Ejemplo 4.17 (un qubit): K, autovalores y Kc = 0')
xs = np.array([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4])


def phi1(x):                        # U(x) = e^{ixZ} H |0>
    return np.array([np.exp(1j * x), np.exp(-1j * x)]) / np.sqrt(2)


K = np.array([[abs(np.vdot(phi1(a), phi1(b))) ** 2 for b in xs] for a in xs])
print('K =\n', K)
print('autovalores de K:', np.linalg.eigvalsh(K))            # 0, 1, 1, 2
c = np.array([1, -1, 1, -1])
print('K c =', K @ c)                                        # 0
# rho(x) = (I + cos(2x) X - sin(2x) Y)/2
X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); I = np.eye(2)
for x in xs:
    rho = np.outer(phi1(x), phi1(x).conj())
    assert np.allclose(rho, (I + np.cos(2 * x) * X - np.sin(2 * x) * Y) / 2)
print('rho(x) = (I + cos(2x) X - sin(2x) Y)/2: comprobado en los 4 puntos')

# ---------------------------------------------------------------------
titulo('Ejemplos 4.26 y 4.28 (continuación): matriz estimada con R = 100')
Kh = np.array([[1, .51, 0, .59],
               [.51, 1, .43, 0],
               [0, .43, 1, .53],
               [.59, 0, .53, 1]])
E = Kh - K
c = np.array([1, -1, 1, -1]) / 2
print('E =\n', E)
print('c^T E c =', c @ E @ c)                                # -0,03
lam, Q = np.linalg.eigh(Kh)
print('autovalores de Kh:', lam)                             # -0,0362 0,984 1,016 2,0362
q = Q[:, 0] * np.sign(Q[0, 0])
print('autovector de lambda_min:', q)
Kt = Q @ np.diag(np.maximum(lam, 0)) @ Q.T                   # Teorema 4.27
print('Kt =\n', Kt)
print('autovalores de Kt:', np.linalg.eigvalsh(Kt))
print('||Kh - Kt||_F =', np.linalg.norm(Kh - Kt))           # 0,0362
print('||Kt - K||_F  =', np.linalg.norm(Kt - K))            # 0,1621
print('||Kh - K||_F  =', np.linalg.norm(Kh - K))            # 0,1673

# ---------------------------------------------------------------------
titulo('Ejemplo 4.20 (mapa ZZ): tabla de amplitudes y kappa(x, z) = 0,3461')
# Datos exactos de los ficheros de Havlícek: múltiplos de 2*pi/100 (en el texto, redondeados
# a 4 decimales: x = (5,7805; 3,9584), z = (6,0319; 0,4398)).
g = 2 * np.pi / 100
x = np.array([92, 63]) * g; z = np.array([96, 7]) * g
print('phi_12(x) =', (np.pi - x[0]) * (np.pi - x[1]))       # 2,1555
th = fases_diagonal(x)
print('fases (00, 01, 10, 11):', th)
H2 = hadamard_n(2); D = np.exp(1j * th)
psi = np.array([1, 0, 0, 0], dtype=complex)
pasos = [('H|00>', H2 @ psi)]
pasos.append(('U H|00>', D * pasos[-1][1]))
pasos.append(('H U H|00>', H2 @ pasos[-1][1]))
pasos.append(('|Phi(x)>', D * pasos[-1][1]))
for nombre, v in pasos:
    print(f'{nombre:12s}', v)
print(f"{'|Phi(z)>':12s}", estado(z))
ov = np.vdot(estado(x), estado(z))
print('<Phi(x)|Phi(z)> =', ov, '  kappa =', abs(ov) ** 2)    # 0,5399-0,2337i ; 0,3461

# ---------------------------------------------------------------------
titulo('Sección 3.2: desviación típica con R = 1000 y R para eps = 0,01, eta = 0,05')
p = abs(ov) ** 2
print('sqrt(p(1-p)/1000) =', np.sqrt(p * (1 - p) / 1000))   # 0,0150
print('1/(4 eta eps^2)   =', 1 / (4 * 0.05 * 0.01 ** 2))    # 50000

# ---------------------------------------------------------------------
titulo('Proposición 4.19: Qiskit (zz_feature_map) da el mismo kernel')
try:
    from qiskit.circuit.library import zz_feature_map
    from qiskit.quantum_info import Statevector
    rng = np.random.default_rng(0)
    P = rng.uniform(0, 2 * np.pi, size=(6, 2))
    fm = zz_feature_map(2, reps=2)
    Sq = np.array([Statevector(fm.assign_parameters(p)).data for p in P])
    Kq = np.abs(Sq.conj() @ Sq.T) ** 2
    print('max |K_qiskit - K_numpy| =', np.abs(Kq - matriz_kernel(P)).max())
    print('(el estado de Qiskit es el conjugado del de Havlícek salvo fase:',
          np.allclose(abs(np.vdot(Sq[0], estado(P[0]).conj())), 1), ')')
except ImportError:
    print('qiskit no está instalado: se omite esta comprobación')
