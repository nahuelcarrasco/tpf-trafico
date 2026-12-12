# Resultados — H4: Tándem CPU (FIFO) → Enlace (TBF 25 Mbit/s)

Directorio analizado: `/home/unrc/labFinal_trafico/results/h4_rapido`

## 1. Comparación por etapas frente a la Red de Jackson

| $\rho_{\text{cpu}}$ nom. | $\rho_{\text{red}}$ nom. | $\rho_{\text{cpu}}$ real | $\rho_{\text{red}}$ real | CPU med. / Jackson (ms) | Red med. / Jackson (ms) | Total medido (ms) | IC 95% (ms) | Total Jackson (ms) | Diferencia (%) | Corr($T_{\text{cpu}}, T_{\text{red}}$) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 0.50 | 0.558 | 0.491 | 22.11 / 26.10 | 12.94 / 19.97 | **35.05** | 5.36 | 46.07 | -23.9% | +0.057 |
| 0.50 | 0.70 | 0.586 | 0.710 | 23.59 / 26.61 | 33.14 / 45.89 | **56.73** | 13.37 | 72.50 | -21.8% | +0.042 |
| 0.50 | 0.85 | 0.536 | 0.866 | 23.61 / 23.84 | 79.71 / 133.49 | **103.32** | 20.91 | 157.33 | -34.3% | +0.108 |
| 0.70 | 0.50 | 0.779 | 0.505 | 52.34 / 49.80 | 7.22 / 14.47 | **59.56** | 22.55 | 64.26 | -7.3% | -0.043 |
| 0.70 | 0.70 | 0.795 | 0.707 | 46.59 / 54.33 | 27.14 / 33.72 | **73.73** | 26.01 | 88.05 | -16.3% | +0.300 |
| 0.70 | 0.85 | 0.764 | 0.847 | 41.53 / 46.14 | 55.97 / 78.82 | **97.50** | 17.73 | 124.97 | -22.0% | -0.071 |

## 2. Verificación de los supuestos de Jackson (Burke e independencia)

- **Pérdidas en `r_bn` (`tbf`):** 0 paquetes descartados en toda la serie (cola pura sin pérdidas).
- **Independencia entre etapas (Teorema de Burke):** la correlación lineal entre el tiempo en CPU ($T_{\text{cpu}}$) y el tiempo en red ($T_{\text{red}}$) de cada pedido es $|r| \le 0.300$ (prácticamente nula): sufrir demora en el servidor web no aumenta la demora en el enlace.
- **Lectura física de las diferencias:**
  1. *Etapa 1 (CPU):* el costo fijo $s_0$ por pedido suma una componente determinista ($c^2_{S_1} < 1$), lo que reduce ligeramente la espera respecto a una M/M/1 pura y suaviza el proceso de salida hacia `r_bn`.
  2. *Etapa 2 (Enlace):* el modelo M/M/1 trata cada respuesta como un cliente indivisible, mientras que en la red real cada respuesta de $R$ bytes viaja segmentada en tramas Ethernet de 1514 B reguladas por TCP.
