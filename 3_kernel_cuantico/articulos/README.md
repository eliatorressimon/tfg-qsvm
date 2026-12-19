# Artículos

## Los dos artículos de base

El método del TFG sale de estos dos artículos. Su teoría, con las demostraciones completas, está en el capítulo [`capitulo_kernels/`](capitulo_kernels/) (`kernels.tex`, con sus figuras en `figuras/`).

1. V. Havlíček, A. D. Córcoles, K. Temme, A. W. Harrow, A. Kandala, J. M. Chow y J. M. Gambetta, *Supervised learning with quantum-enhanced feature spaces*, Nature 567, 209–212 (2019). <https://doi.org/10.1038/s41586-019-0980-2>
   Propone el kernel cuántico con el mapa ZZ, lo estima con disparos en un ordenador de IBM y lo usa en una SVM clásica. El capítulo reproduce su experimento con kernel directo.
2. M. Schuld y N. Killoran, *Quantum machine learning in feature Hilbert spaces*, Physical Review Letters 122, 040504 (2019). <https://doi.org/10.1103/PhysRevLett.122.040504>
   Da el marco teórico: un mapa de características cuántico define un kernel (teorema 1) y su espacio de Hilbert con núcleo reproductor son modelos lineales (teorema 2).

## Tres artículos recientes que los citan

3. R. Sipakov, *Statevector-to-Hardware Reconstruction of a Four-Qubit ZZ Quantum Kernel: A Single-Backend Case Study of Three Execution Jobs*, Quantum Reports 8(3), 93 (2026). <https://doi.org/10.3390/quantum8030093>
   Compara el kernel ZZ de cuatro qubits simulado con el medido en un ordenador real de IBM.
4. R. Bhalgami, *Empirical Evaluation of Quantum Kernel Methods for Classification: A Comparative Study with Classical Kernels*, arXiv:2610.42029 (2026).
   Compara kernels cuánticos con kernels clásicos en otros conjuntos de datos, con atención al ancho de banda y al número de disparos.
5. D. T. Do y D. T. Nguyen, *Adaptive Low-Rank Quantum Kernel Acquisition under Finite-Shot Measurements: Perturbation Guarantees for QSVMs*, arXiv:2611.03777 (2026).
   Mide solo algunas columnas de la matriz del kernel y reconstruye el resto aprovechando que tiene rango bajo.

Los PDF de los artículos no se incluyen porque no son míos; los enlaces llevan a las versiones publicadas.
