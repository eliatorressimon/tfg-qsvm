# Datos de Havlíček et al. (2019)

El experimento usa los datos del método de kernel directo (*Direct Kernel*, conjuntos I, II y III) que publicaron los autores junto al artículo:

V. Havlíček et al., *Supervised learning with quantum-enhanced feature spaces*, Nature 567, 209–212 (2019). <https://doi.org/10.1038/s41586-019-0980-2>

Esos archivos no se incluyen en el repositorio porque no son míos (el `.gitignore` los excluye). Para reproducir el experimento, copia en esta carpeta los siguientes archivos:

- `Direct_Kernel_Set_I_Training.csv`, `Direct_Kernel_Set_II_Training.csv`, `Direct_Kernel_Set_III_Training.csv`
- `Direct_Kernel_Set_I_Classifications_ResultsOnly.csv`, `Direct_Kernel_Set_II_Classifications_ResultsOnly.csv`, `Direct_Kernel_Set_III_Classifications_ResultsOnly.csv`
- `Direct_Kernel_Set_I_Classifications.csv`, `Direct_Kernel_Set_II_Classifications.csv` (con la columna del discriminante)

Los resultados que salen con ellos están ya guardados en `../resultados/`.
