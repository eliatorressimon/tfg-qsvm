"""Lectura de los datos de Havlíček et al. (2019), Direct_Kernel Sets I-III."""
import os
import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))
# Los CSV de Havlíček et al. van en la carpeta datos/ (ver datos/LEEME.md).
CARPETA = os.path.join(_AQUI, 'datos')


def _leer(nombre):
    import csv
    filas = []
    with open(os.path.join(CARPETA, nombre), encoding='utf-8-sig') as f:
        lector = csv.reader(f)
        cab = next(lector)
        for r in lector:
            if not r or r[1] == '':
                continue
            filas.append(r)
    return cab, filas


def entrenamiento(conjunto):
    """conjunto en {'I','II','III'}; devuelve X (40,2), y (40,)."""
    _, filas = _leer(f'Direct_Kernel_Set_{conjunto}_Training.csv')
    X = np.array([[float(r[1]), float(r[2])] for r in filas])
    y = np.array([int(r[3]) for r in filas])
    return X, y


def prueba(conjunto):
    """Puntos de clasificación: X, y, resultado del artículo, y (si existe)
    el discriminante sum_i y_i alpha_i K(x_i, s) + b del artículo."""
    _, filas = _leer(f'Direct_Kernel_Set_{conjunto}_Classifications_ResultsOnly.csv')
    X = np.array([[float(r[1]), float(r[2])] for r in filas])
    y = np.array([int(r[3]) for r in filas])
    res = np.array([int(r[4]) for r in filas])
    disc = None
    ruta = os.path.join(CARPETA, f'Direct_Kernel_Set_{conjunto}_Classifications.csv')
    if os.path.exists(ruta):
        _, f2 = _leer(f'Direct_Kernel_Set_{conjunto}_Classifications.csv')
        X2 = np.array([[float(r[1]), float(r[2])] for r in f2])
        assert np.allclose(X2, X)
        disc = np.array([float(r[4]) for r in f2])
    return X, y, res, disc
