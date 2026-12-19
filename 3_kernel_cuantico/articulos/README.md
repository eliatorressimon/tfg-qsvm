# Artículos

Cada artículo está en su carpeta, con su resumen al lado. Los resúmenes incluyen comentarios y comprobaciones propias, marcados en gris.

| Carpeta | Artículo | PDF del artículo | Resumen |
|---|---|---|---|
| [`1_havlicek_2019/`](1_havlicek_2019/) | Havlíček et al., Nature 2019 | enlace (no se puede redistribuir) | informe a fondo |
| [`2_schuld_killoran_2019/`](2_schuld_killoran_2019/) | Schuld y Killoran, PRL 2019 | enlace (no se puede redistribuir) | resumen |
| [`3_sipakov_2026/`](3_sipakov_2026/) | Sipakov, Quantum Reports 2026 | sí (CC BY 4.0) | informe a fondo |
| [`4_bhalgami_2026/`](4_bhalgami_2026/) | Bhalgami, arXiv 2026 | sí (CC BY 4.0) | resumen breve |
| [`5_do_nguyen_2026/`](5_do_nguyen_2026/) | Do y Nguyen, arXiv 2026 | sí (CC BY 4.0) | resumen breve |

La teoría de los dos artículos de base, con las demostraciones completas, está en el capítulo [`capitulo_kernels/`](capitulo_kernels/) (`kernels.tex`, con sus figuras en `figuras/`).

## Los dos artículos de base

1. V. Havlíček, A. D. Córcoles, K. Temme, A. W. Harrow, A. Kandala, J. M. Chow y J. M. Gambetta, *Supervised learning with quantum-enhanced feature spaces*, Nature 567, 209–212 (2019). <https://doi.org/10.1038/s41586-019-0980-2> · Versión gratuita: <https://arxiv.org/abs/1804.11326>
   Propone el kernel cuántico con el mapa ZZ, lo estima con disparos en un ordenador de IBM y lo usa en una SVM clásica. El capítulo reproduce su experimento con kernel directo.
2. M. Schuld y N. Killoran, *Quantum machine learning in feature Hilbert spaces*, Physical Review Letters 122, 040504 (2019). <https://doi.org/10.1103/PhysRevLett.122.040504> · Versión gratuita: <https://arxiv.org/abs/1803.07128>
   Da el marco teórico: un mapa de características cuántico define un kernel (teorema 1) y su espacio de Hilbert con núcleo reproductor son modelos lineales (teorema 2).

## Tres artículos recientes que los citan

3. R. Sipakov, *Statevector-to-Hardware Reconstruction of a Four-Qubit ZZ Quantum Kernel: A Single-Backend Case Study of Three Execution Jobs*, Quantum Reports 8(3), 93 (2026). <https://doi.org/10.3390/quantum8030093>
   Compara el kernel ZZ de cuatro qubits simulado con el medido en un ordenador real de IBM. El PDF es la versión 2 del preprint (Preprints.org, doi 10.20944/preprints202607.1645.v2), con los mismos resultados que la versión publicada.
4. R. Bhalgami, *Empirical Evaluation of Quantum Kernel Methods for Classification: A Comparative Study with Classical Kernels*, arXiv:2610.42029 (2026). <https://arxiv.org/abs/2610.42029>
   Compara kernels cuánticos con kernels clásicos en otros conjuntos de datos, con atención al ancho de banda y al número de disparos.
5. D. T. Do y D. T. Nguyen, *Adaptive Low-Rank Quantum Kernel Acquisition under Finite-Shot Measurements: Perturbation Guarantees for QSVMs*, arXiv:2611.03777 (2026). <https://arxiv.org/abs/2611.03777>
   Mide solo algunas columnas de la matriz del kernel y reconstruye el resto aprovechando que tiene rango bajo.

## Licencias

- Los PDF de los artículos 3, 4 y 5 se incluyen tal cual, sin cambios, bajo su licencia Creative Commons Attribution 4.0 (<https://creativecommons.org/licenses/by/4.0/>). Los derechos son de sus autores.
- Los artículos 1 y 2 tienen los derechos de sus revistas (Nature y Physical Review Letters), así que solo se enlazan.
- Los resúmenes son apuntes de estudio, como el resto de apuntes del repositorio.
