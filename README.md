# SVM con kernels cuánticos (QSVM)

Trabajo de Fin de Grado del Grado en Matemáticas, Universidad Complutense de Madrid.

**Autora:** Elia Torres Simón · **Tutor:** Luis Fernando Llana Díaz · **Entrega prevista:** julio de 2027 (trabajo en curso)

> **In English.** Bachelor's thesis in Mathematics (Complutense University of Madrid) on *quantum kernel methods*: support vector machines whose kernel is estimated on a quantum computer, following Havlíček et al. (Nature, 2019). The repository is organised in three parts: (1) SVM theory and my own implementations (primal soft margin by subgradient descent, hard-margin dual with SLSQP, checked against scikit-learn); (2) quantum computing notes, from the fundamentals to the Deutsch, Deutsch–Jozsa, Simon and Grover algorithms, with Qiskit notebooks; (3) the quantum-kernel chapter (theory with full proofs, the ZZ feature map, finite-shot estimation and the correction of non-PSD kernel matrices) and the code that reproduces Havlíček et al.'s direct-kernel experiment. The documentation is in Spanish.

## La idea

Una SVM solo necesita productos escalares entre los datos, es decir, un *kernel*. Un ordenador cuántico de $n$ qubits calcula de forma natural productos internos entre estados de un espacio de Hilbert de dimensión $2^n$. El método de kernel cuántico (Havlíček et al., 2019) consiste en:

1. **Codificar** cada dato $x$ en un estado cuántico $|\phi(x)\rangle = U(x)|0\cdots0\rangle$ mediante un circuito.
2. **Estimar el kernel** $K(x, y) = |\langle\phi(x)|\phi(y)\rangle|^2$ con un circuito: aplicar $U(y)$, después $U(x)^\dagger$, y medir. La probabilidad de obtener $0\cdots0$ es exactamente $K(x, y)$.
3. **Resolver la SVM dual** con esa matriz de kernel. La optimización sigue siendo clásica y convexa.

El objetivo es implementarlo de principio a fin, compararlo con kernels clásicos (lineal, RBF), demostrar que el kernel cuántico es semidefinido positivo y estudiar sus limitaciones: el error por número finito de disparos y la concentración exponencial.

## Resultados hasta ahora

**SVM de margen duro por la vía dual** (`1_svm/codigo/svm_dual.py`, Iris Setosa frente a Versicolor, con el largo del sépalo y el del pétalo). El dual se resuelve con SLSQP imponiendo $\alpha_i \ge 0$ y $\sum_i \alpha_i y_i = 0$. Salen 2 vectores de soporte, con largo del pétalo 1.9 y 3.0, y la solución es $w = (0,\ 20/11) \approx (0,\ 1.818)$, $b = -49/11 \approx -4.455$: la frontera es la recta "largo del pétalo $= 2.45$", justo a mitad de los dos vectores de soporte, y el ancho del margen es $2/\lVert w\rVert = 1.1 = 3.0 - 1.9$. El script comprueba las condiciones KKT ($\sum_i \alpha_i y_i \approx 10^{-14}$, $\min_i y_i(w^Tx_i + b) = 1.0000$) y `sklearn.svm.SVC` con kernel lineal y $C = 10^6$ da la misma frontera ($w \approx (0.001,\ 1.818)$, $b \approx -4.460$).

<p align="center">
  <img src="1_svm/teoria/diagrama2.png" alt="Frontera de margen duro y vectores de soporte en Iris" width="560">
</p>

**Primer kernel cuántico** (`2_cuantica/teoria_fundamentos/notebooks_qiskit/qiskit_leccion3.ipynb`, experimento 8). Con la codificación de un qubit $|\phi(x)\rangle = R_y(x)|0\rangle$, el kernel exacto para $x = 0.3$, $y = 1.2$ es $\cos^2\frac{x-y}{2} = 0.8108$; el circuito de estimación con 10 000 disparos da 0.8143 en la ejecución guardada en el notebook, dentro del error típico $\sqrt{K(1-K)/N} \approx 0.004$.

**Reproducción del experimento de Havlíček et al.** (`3_kernel_cuantico/codigo_experimento/`). Con el kernel exacto del mapa ZZ de dos qubits y mi SVM dual sobre los mismos 40 puntos de entrenamiento del artículo, la exactitud en los puntos de prueba es del 100 %, 99,75 % y 98,75 % en los conjuntos I, II y III (el artículo, con el kernel medido en el ordenador de IBM, obtiene 100 %, 100 % y 94,75 %). La SVM propia da los mismos vectores soporte que `sklearn.svm.SVC`, y la matriz del kernel tiene rango exactamente 16 = 4², como predice la teoría. Al estimar el kernel con un número finito de disparos, la matriz estimada con 40 puntos no es nunca semidefinida positiva; el capítulo explica por qué y cómo corregirla.

## Estructura del repositorio

```
├── 1_svm/
│   ├── teoria/                   SVM: margen, dual, KKT, kernels, margen suave (LaTeX y PDF)
│   └── codigo/
│       ├── svm_primal.py         Margen flexible en el primal, descenso de subgradiente (billetes)
│       ├── svm_dual.py           Margen estricto por la vía dual con SLSQP (Iris)
│       └── billetes.csv          Banknote Authentication (UCI); fuente y licencia en billetes_LEEME.md
├── 2_cuantica/
│   ├── teoria_fundamentos/       Apuntes de computación cuántica (un sistema, varios sistemas, circuitos)
│   │   ├── cnot_composicion/     Del circuito a la matriz: composición con la CNOT
│   │   └── notebooks_qiskit/     Comprobaciones en Qiskit de los apuntes, incluido un primer kernel
│   ├── teoria_algoritmos/        Resumen de Deutsch, Deutsch-Jozsa, Simon y Grover
│   └── codigo_algoritmos/        Los cuatro algoritmos implementados en Qiskit
├── 3_kernel_cuantico/
│   ├── articulos/                Cinco artículos, cada uno con su resumen; capítulo «Kernels cuánticos»
│   ├── codigo_experimento/       Kernel ZZ, SVM dual con kernel, disparos y reproducción de Havlíček et al.
│   └── codigo_articulos/         Pendiente: experimentos propios con otros conjuntos de datos
├── requirements.txt
└── LICENSE
```

Los scripts y notebooks guardan sus figuras junto al documento LaTeX que las usa.

## Cómo ejecutarlo

Con Python 3.9 o posterior:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python 1_svm/codigo/svm_primal.py                         # margen suave, primal
python 1_svm/codigo/svm_dual.py                           # margen duro, dual
jupyter notebook 2_cuantica/                              # notebooks de Qiskit
python 3_kernel_cuantico/codigo_experimento/experimento.py   # necesita los datos de Havlíček (ver su LEEME)
```

Probado con Python 3.9 y Qiskit 2.2.3. Los documentos LaTeX se compilan con `pdflatex` (el cuaderno de cuántica usa `quantikz` para los circuitos).

## Estado

- [x] Teoría de SVM: primal, dual, KKT, kernels, margen suave
- [x] SVM primal de margen suave (subgradiente) y dual de margen duro (SLSQP)
- [x] Fundamentos de computación cuántica: un sistema, varios sistemas, circuitos
- [x] Algoritmos cuánticos: Deutsch, Deutsch-Jozsa, Simon y Grover, en teoría y en Qiskit
- [x] Kernels cuánticos: teoremas de Schuld y Killoran, mapa ZZ, el kernel es semidefinido positivo
- [x] SVM dual de margen suave con kernel genérico, validada contra `sklearn.svm.SVC`
- [x] Estimación con disparos y corrección de matrices no semidefinidas; reproducción del experimento de Havlíček et al.
- [x] Lectura de tres artículos recientes (Sipakov, Bhalgami, Do y Nguyen), con resúmenes
- [ ] Experimentos propios con otros conjuntos de datos, comparación con kernels clásicos y limitaciones (concentración exponencial)

## Referencias principales

- P. Rebentrost, M. Mohseni y S. Lloyd, *Quantum support vector machine for big data classification*, Phys. Rev. Lett. 113, 130503 (2014).
- V. Havlíček et al., *Supervised learning with quantum-enhanced feature spaces*, Nature 567, 209–212 (2019).
- M. Schuld y N. Killoran, *Quantum machine learning in feature Hilbert spaces*, Phys. Rev. Lett. 122, 040504 (2019).
- Y. Liu, S. Arunachalam y K. Temme, *A rigorous and robust quantum speed-up in supervised machine learning*, Nature Physics 17, 1013–1017 (2021).
- S. Thanasilp, S. Wang, M. Cerezo y Z. Holmes, *Exponential concentration in quantum kernel methods*, Nature Communications 15, 5200 (2024).
- J. Watrous, *Understanding Quantum Information and Computation*, IBM Quantum Learning.

## Licencia

El código (archivos `.py` y `.ipynb`) se distribuye bajo licencia MIT (ver [`LICENSE`](LICENSE)). Los apuntes (archivos `.tex` y `.pdf`) son material propio de estudio; © Elia Torres Simón, todos los derechos reservados. Los datos de `1_svm/codigo/billetes.csv` conservan su licencia original (CC BY 4.0). Los PDF de los artículos de `3_kernel_cuantico/articulos/` son de sus autores y se incluyen bajo su licencia CC BY 4.0 (detalles en su README).
