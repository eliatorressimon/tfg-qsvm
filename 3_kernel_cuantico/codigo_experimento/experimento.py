"""
Experimentos del capítulo de kernels cuánticos.

  A. Kernel ideal sobre los datos de Havlíček et al. (Direct_Kernel, Sets I-III):
     SVM propia frente a sklearn, exactitud de prueba, comparación con la
     tabla II del suplemento (producto interno <w, w_ideal> de la Fig. 6).
  B. Estimación con R disparos: error ||K^ - K||_2, autovalor mínimo,
     frecuencia de matrices no semidefinidas, exactitud con K^ y con su
     proyección semidefinida; comparación m = 40 frente a m = 10 puntos.
  C. Comprobación con circuitos de Qiskit (StatevectorSampler).
  D. Figuras.

Uso:  python experimento.py
      (escribe en resultados/ y en las figuras del capítulo, ../articulos/capitulo_kernels/figuras/)
"""
import os
import re
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.svm import SVC

from kernel_zz import matriz_kernel, estado, fases_diagonal
from datos_havlicek import entrenamiento, prueba
from svm_dual_kernel import SVMDual

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(AQUI, 'resultados')
FIG = os.path.join(AQUI, '..', 'articulos', 'capitulo_kernels', 'figuras')
os.makedirs(RES, exist_ok=True)
os.makedirs(FIG, exist_ok=True)

AZUL, NARANJA, AGUA, GRIS = '#2a78d6', '#eb6834', '#1baf7a', '#52514e'
plt.rcParams.update({'font.family': 'serif', 'font.size': 9,
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': '#e4e3df', 'grid.linewidth': 0.6})

C_DURO = 1e6           # margen "duro" (Havlíček: alpha_i >= 0 sin cota)
CONJUNTOS = ['I', 'II', 'III']


# ---------------------------------------------------------------------------
# Tabla II del suplemento (vectores soporte y alpha obtenidos con K^ experimental)
# ---------------------------------------------------------------------------
def tabla_II():
    """Lee la tabla II del texto del suplemento y asigna cada vector soporte a
    su conjunto de entrenamiento por coincidencia exacta de coordenadas."""
    txt = open(os.path.join(AQUI, 'tabla_II_suplemento.txt'), encoding='utf-8').read()
    pts = re.findall(r'\[([\d.]+),([\d.]+)\]\s+([\d.]+)\s+([+-]1)', txt)
    sesgo = {'I': -0.1090, 'II': 0.2102, 'III': -0.1865}   # leídos de la tabla
    alpha = {S: np.zeros(40) for S in CONJUNTOS}
    tr = {S: entrenamiento(S) for S in CONJUNTOS}
    for p in pts:
        c = np.array([float(p[0]), float(p[1])])
        for S in CONJUNTOS:
            d = np.linalg.norm(tr[S][0] - c, axis=1)
            if d.min() < 1e-3:
                j = int(d.argmin())
                assert tr[S][1][j] == int(p[3])
                alpha[S][j] = float(p[2])
    return alpha, sesgo


def kernel_estimado(K, R, rng, diagonal_uno=True):
    """K^_ij = r_ij / R con r_ij ~ Binomial(R, K_ij) (frecuencia de 0^n en R
    disparos del circuito U(x_j)^dagger U(x_i)). Simétrica; diagonal = 1."""
    K = np.clip(K, 0.0, 1.0)
    if K.shape[0] == K.shape[1] and diagonal_uno:
        m = K.shape[0]
        Kh = np.eye(m)
        iu = np.triu_indices(m, 1)
        Kh[iu] = rng.binomial(R, K[iu]) / R
        return Kh + np.triu(Kh, 1).T
    return rng.binomial(R, K) / R


def proyeccion_sdp(A):
    """Matriz semidefinida positiva más cercana a A (simétrica) en norma de
    Frobenius: se anulan los autovalores negativos."""
    lam, Q = np.linalg.eigh((A + A.T) / 2)
    return (Q * np.maximum(lam, 0)) @ Q.T


# ---------------------------------------------------------------------------
def parte_A():
    alpha_pap, b_pap = tabla_II()
    out = {}
    for S in CONJUNTOS:
        X, y = entrenamiento(S)
        Xt, yt, res, disc = prueba(S)
        K = matriz_kernel(X)
        Kt = matriz_kernel(Xt, X)
        lam = np.linalg.eigvalsh(K)
        propia = SVMDual(C=C_DURO).fit(K, y)
        sk = SVC(kernel='precomputed', C=C_DURO, tol=1e-10).fit(K, y)
        a_sk = np.zeros(len(y)); a_sk[sk.support_] = np.abs(sk.dual_coef_[0])
        f_p = propia.decision(Kt)
        f_s = sk.decision_function(Kt)
        u = alpha_pap[S] * y          # alpha_i y_i del artículo
        v = propia.alpha * y
        cos = (u @ K @ v) / np.sqrt((u @ K @ u) * (v @ K @ v))
        f_pap_ideal = Kt @ u + b_pap[S]
        d = {
            'm': len(y), 'm_prueba': len(yt),
            'rango_K': int(np.sum(lam > 1e-10)), 'lam_min': float(lam.min()),
            'lam_max': float(lam.max()),
            'svm_propia_exito': bool(propia.exito),
            'nSV_propia': int(len(propia.sv)), 'nSV_sklearn': int(len(sk.support_)),
            'SV_iguales': bool(set(propia.sv) == set(sk.support_)),
            'max_dif_alpha': float(np.max(np.abs(propia.alpha - a_sk))),
            'b_propia': float(propia.b), 'b_sklearn': float(sk.intercept_[0]),
            'max_dif_decision': float(np.max(np.abs(f_p - f_s))),
            'min_margen_entren': float(np.min(y * propia.decision(K))),
            'exactitud_prueba_ideal': float(np.mean(propia.predict(Kt) == yt)),
            'errores_ideal': int(np.sum(propia.predict(Kt) != yt)),
            'exactitud_prueba_articulo': float(np.mean(res == yt)),
            'errores_articulo': int(np.sum(res != yt)),
            'nSV_articulo': int(np.sum(alpha_pap[S] > 0)),
            'SV_comunes_articulo': int(len(set(propia.sv) & set(np.nonzero(alpha_pap[S])[0]))),
            'cos_w_articulo_w_ideal': float(cos),
            'exactitud_alpha_articulo_kernel_ideal': float(np.mean(np.where(f_pap_ideal >= 0, 1, -1) == yt)),
        }
        if disc is not None:
            d['signo_discriminante_articulo_igual_etiqueta'] = float(np.mean(np.sign(disc) == yt))
            d['corr_discriminante_articulo_vs_ideal'] = float(np.corrcoef(disc, f_p)[0, 1])
        out[S] = d
    return out


# ---------------------------------------------------------------------------
RS = [10, 30, 100, 300, 1000, 3000, 10000, 50000]


def parte_B(n_rep=200, semilla=2026):
    rng = np.random.default_rng(semilla)
    out = {}
    for S in CONJUNTOS:
        X, y = entrenamiento(S)
        Xt, yt, _, _ = prueba(S)
        K = matriz_kernel(X)
        Kt = matriz_kernel(Xt, X)
        ideal = SVC(kernel='precomputed', C=C_DURO, tol=1e-8).fit(K, y)
        v = np.zeros(40); v[ideal.support_] = ideal.dual_coef_[0]
        # subconjunto de m = 10 puntos (5 por clase)
        sub = np.r_[np.where(y == 1)[0][:5], np.where(y == -1)[0][:5]]
        K10 = K[np.ix_(sub, sub)]
        filas = []
        for R in RS:
            err, lmin, lmin10, nosdp, nosdp10 = [], [], [], 0, 0
            acc_b, acc_p, cosw, err_p = [], [], [], []
            for _ in range(n_rep):
                Kh = kernel_estimado(K, R, rng)
                lam = np.linalg.eigvalsh(Kh)
                err.append(np.linalg.norm(Kh - K, 2))
                lmin.append(lam[0]); nosdp += lam[0] < 0
                Kp = proyeccion_sdp(Kh)
                err_p.append(np.linalg.norm(Kp - K, 2))
                Kh10 = kernel_estimado(K10, R, rng)
                l10 = np.linalg.eigvalsh(Kh10)[0]
                lmin10.append(l10); nosdp10 += l10 < 0
                Kth = kernel_estimado(Kt, R, rng)           # algoritmo 4
                for Kentr, lista in ((Kh, acc_b), (Kp, acc_p)):
                    clf = SVC(kernel='precomputed', C=C_DURO, tol=1e-6, max_iter=200000).fit(Kentr, y)
                    lista.append(np.mean(clf.predict(Kth) == yt))
                    if lista is acc_b:
                        u = np.zeros(40); u[clf.support_] = clf.dual_coef_[0]
                        cosw.append((u @ K @ v) / np.sqrt((u @ K @ u) * (v @ K @ v)))
            filas.append({
                'R': R,
                'err_op_media': float(np.mean(err)),
                'err_op_proy_media': float(np.mean(err_p)),
                'lam_min_media': float(np.mean(lmin)), 'lam_min_p05': float(np.percentile(lmin, 5)),
                'frac_no_sdp_m40': nosdp / n_rep,
                'lam_min10_media': float(np.mean(lmin10)), 'frac_no_sdp_m10': nosdp10 / n_rep,
                'exactitud_bruta_media': float(np.mean(acc_b)),
                'exactitud_bruta_min': float(np.min(acc_b)),
                'exactitud_proy_media': float(np.mean(acc_p)),
                'exactitud_proy_min': float(np.min(acc_p)),
                'cos_w_media': float(np.mean(cosw)),
            })
            print(S, filas[-1])
        out[S] = {'lam_min_K10': float(np.linalg.eigvalsh(K10)[0]), 'filas': filas}
    return out


# ---------------------------------------------------------------------------
def parte_C(R=1000, semilla=7):
    """Matriz K^ del Set III estimada ejecutando de verdad los 780 circuitos."""
    from qiskit.circuit.library import zz_feature_map
    from qiskit.primitives import StatevectorSampler
    X, y = entrenamiento('III')
    K = matriz_kernel(X)
    fm = zz_feature_map(2, reps=2)
    pares, circuitos = [], []
    for i in range(40):
        for j in range(i + 1, 40):
            qc = fm.assign_parameters(X[i]).compose(fm.assign_parameters(X[j]).inverse())
            qc.measure_all()
            pares.append((i, j)); circuitos.append(qc)
    res = StatevectorSampler(seed=semilla).run(circuitos, shots=R).result()
    Kh = np.eye(40)
    for (i, j), r in zip(pares, res):
        Kh[i, j] = Kh[j, i] = r.data.meas.get_counts().get('00', 0) / R
    lam = np.linalg.eigvalsh(Kh)
    E = Kh - K
    return {'R': R, 'lam_min': float(lam[0]), 'n_autovalores_negativos': int(np.sum(lam < 0)),
            'err_op': float(np.linalg.norm(E, 2)), 'err_frob': float(np.linalg.norm(E)),
            'max_err_entrada': float(np.max(np.abs(E))),
            'cota_frob_m_por_max': float(40 * np.max(np.abs(E)))}, Kh, K


# ---------------------------------------------------------------------------
def figura_conjunto(S='III'):
    X, y = entrenamiento(S)
    Xt, yt, res, _ = prueba(S)
    K = matriz_kernel(X)
    clf = SVMDual(C=C_DURO).fit(K, y)
    g = np.linspace(0, 2 * np.pi, 121)
    G = np.array([[a, b] for b in g for a in g])
    F = clf.decision(matriz_kernel(G, X)).reshape(len(g), len(g))
    fig, ax = plt.subplots(figsize=(4.2, 4.0))
    ax.grid(False)
    ax.contourf(g, g, F, levels=[-1e9, 0, 1e9], colors=['#fbe3d9', '#dde9f8'])
    ax.contour(g, g, F, levels=[0], colors=GRIS, linewidths=1.0)
    mal = clf.predict(matriz_kernel(Xt, X)) != yt
    for lab, col, mk, nom in ((1, AZUL, 'o', '$+1$'), (-1, NARANJA, '^', '$-1$')):
        sel = y == lab
        ax.scatter(X[sel, 0], X[sel, 1], c=col, marker=mk, s=34, edgecolors='white',
                   linewidths=0.8, label=f'entrenamiento {nom}', zorder=3)
    ax.scatter(X[clf.sv, 0], X[clf.sv, 1], s=110, facecolors='none', edgecolors='k',
               linewidths=0.9, label='vectores soporte', zorder=4)
    ax.scatter(Xt[mal, 0], Xt[mal, 1], marker='x', c='k', s=40, linewidths=1.2,
               label='prueba mal clasificados', zorder=5)
    ax.set_xlim(0, 2 * np.pi); ax.set_ylim(0, 2 * np.pi)
    ax.set_xticks([0, np.pi, 2 * np.pi]); ax.set_xticklabels(['0', r'$\pi$', r'$2\pi$'])
    ax.set_yticks([0, np.pi, 2 * np.pi]); ax.set_yticklabels(['0', r'$\pi$', r'$2\pi$'])
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False, fontsize=8)
    fig.savefig(os.path.join(FIG, f'conjunto_{S}.pdf'), bbox_inches='tight')
    plt.close(fig)


def figura_disparos(B):
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.6))
    marcas = {'I': 'o', 'II': 's', 'III': '^'}
    Rv = np.array(RS)
    for S in CONJUNTOS:
        f = B[S]['filas']
        axs[0].loglog(Rv, [r['err_op_media'] for r in f], marker=marcas[S], ms=4,
                      lw=1.4, color=AZUL, label=f'Set {S}')
        axs[2].semilogx(Rv, [100 * r['exactitud_bruta_media'] for r in f], marker=marcas[S],
                        ms=4, lw=1.4, color=AZUL, label=f'Set {S}, $\\hat K$')
        axs[2].semilogx(Rv, [100 * r['exactitud_proy_media'] for r in f], marker=marcas[S],
                        ms=4, lw=1.2, ls='--', color=NARANJA, label=f'Set {S}, $\\tilde K$')
    axs[0].loglog(Rv, 40 * 0.5 / np.sqrt(Rv), color=GRIS, lw=0.9, ls=':', label=r'cota $m/(2\sqrt{R})$')
    axs[0].set_xlabel('disparos por entrada $R$'); axs[0].set_title(r'$\|\hat K-K\|_2$ (media)')
    axs[0].legend(frameon=False, fontsize=7)
    f = B['III']['filas']
    axs[1].semilogx(Rv, [100 * r['frac_no_sdp_m40'] for r in f], marker='^', ms=4, lw=1.4,
                    color=AZUL, label='$m=40$')
    axs[1].semilogx(Rv, [100 * r['frac_no_sdp_m10'] for r in f], marker='o', ms=4, lw=1.4,
                    color=NARANJA, label='$m=10$')
    axs[1].set_ylim(-5, 105)
    axs[1].set_xlabel('disparos por entrada $R$'); axs[1].set_title(r'% de $\hat K$ no semidefinidas (Set III)')
    axs[1].legend(frameon=False, fontsize=7)
    axs[2].set_ylim(80, 101)
    axs[2].set_xlabel('disparos por entrada $R$'); axs[2].set_title('exactitud de prueba (%)')
    axs[2].legend(frameon=False, fontsize=6, ncol=2, loc='lower right')
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, 'disparos.pdf'), bbox_inches='tight')
    plt.close(fig)


def figura_espectro(Kh, K, R):
    lam = np.linalg.eigvalsh(K)[::-1]
    lamh = np.linalg.eigvalsh(Kh)[::-1]
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.5))
    k = np.arange(1, 41)
    for ax in axs:
        ax.plot(k, lam, 'o', ms=4, color=AZUL, label='$K$ exacta')
        ax.plot(k, lamh, '^', ms=4, color=NARANJA, label=f'$\\hat K$, $R={R}$')
        ax.axhline(0, color=GRIS, lw=0.8)
        ax.set_xlabel('índice $k$ (autovalores en orden decreciente)')
    axs[0].set_title('autovalores $\\lambda_k$')
    axs[0].legend(frameon=False, fontsize=7)
    axs[1].set_xlim(12.5, 40.5)
    lo = min(lamh[12:].min(), 0) * 1.3
    hi = max(lam[12:].max(), lamh[12:].max()) * 1.15
    axs[1].set_ylim(lo, hi)
    axs[1].set_title('detalle de $k\\geq 13$')
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, 'espectro.pdf'), bbox_inches='tight')
    plt.close(fig)


# ---------------------------------------------------------------------------
if __name__ == '__main__':
    A = parte_A()
    print(json.dumps(A, indent=1))
    json.dump(A, open(os.path.join(RES, 'A_kernel_ideal.json'), 'w'), indent=1)
    Cres, Kh, K = parte_C()
    print(Cres)
    json.dump(Cres, open(os.path.join(RES, 'C_qiskit.json'), 'w'), indent=1)
    figura_conjunto('III')
    figura_espectro(Kh, K, Cres['R'])
    B = parte_B()
    json.dump(B, open(os.path.join(RES, 'B_disparos.json'), 'w'), indent=1)
    figura_disparos(B)
