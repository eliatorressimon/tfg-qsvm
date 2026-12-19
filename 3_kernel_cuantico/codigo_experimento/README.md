# Código del experimento

Reproduce con código propio el experimento de kernel directo de Havlíček et al. (2019): kernel del mapa ZZ con dos qubits, SVM dual propia frente a `sklearn`, estimación del kernel con un número finito de disparos y corrección de las matrices que no salen semidefinidas positivas.

| Archivo | Qué hace |
|---|---|
| `kernel_zz.py` | Estado del mapa ZZ y matriz del kernel exacta |
| `svm_dual_kernel.py` | SVM de margen suave por la vía dual con cualquier matriz de kernel (SLSQP) |
| `datos_havlicek.py` | Lee los datos de Havlíček et al. desde `datos/` (ver `datos/LEEME.md`) |
| `experimento.py` | Experimentos A (kernel exacto), B (disparos) y C (circuitos de Qiskit) y figuras del capítulo |
| `comprobaciones_ejemplos.py` | Rehace las cuentas de los ejemplos del capítulo |
| `tabla_II_suplemento.txt` | Tabla II del suplemento del artículo, para comparar los vectores soporte |
| `resultados/` | Salidas en JSON de los experimentos |

```bash
python experimento.py              # escribe en resultados/ y en ../articulos/capitulo_kernels/figuras/
python comprobaciones_ejemplos.py
```

Requiere `numpy`, `scipy`, `scikit-learn`, `matplotlib` y `qiskit` 2.2.3.
