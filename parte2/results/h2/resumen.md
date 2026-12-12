# Resultados — H2: Cola M/G/1 FIFO

Directorio analizado: `/home/unrc/labFinal_trafico/results/h2`

## 0. Validación del simulador de Lindley (datos sintéticos, N = 55.000 pedidos)

| Caso sintético | Teórico P-K (ms) | Simulador Lindley (ms) | Error relativo (%) |
| :--- | ---: | ---: | ---: |
| M/D/1 (ρ=0.7) | 21.667 | 22.074 | +1.88% |
| M/M/1 (ρ=0.7) | 33.333 | 33.688 | +1.06% |

## 1. Comparación de $E[T]$: Medido vs Pollaczek-Khinchine vs Lindley

| Dist. | $\rho_{\text{cfg}}$ | Reps | $\rho_{\text{pedidos}}$ | $\rho_{\text{cgroup}}$ | $c_s^2$ medido | Medido $E[T]$ (ms) | IC 95% (±ms) | P-K (ms) | Lindley (ms) | Error vs P-K | Error vs Lindley | Little ($\lambda E[T]$ / $L_{\text{emp}}$) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| det | 0.5 | 2 | 0.487 | 0.489 | 0.00 | **16.52** | 0.39 | 16.46 | 16.46 | +0.4% | +0.4% | 0.74 / 0.74 |
| det | 0.7 | 2 | 0.674 | 0.676 | 0.00 | **21.92** | 1.31 | 22.34 | 22.08 | -1.9% | -0.7% | 1.37 / 1.38 |
| det | 0.8 | 2 | 0.761 | 0.761 | 0.00 | **28.34** | 2.58 | 28.15 | 28.86 | +0.7% | -1.8% | 2.02 / 2.02 |
| det | 0.9 | 2 | 0.859 | 0.859 | 0.00 | **40.12** | 4.41 | 43.36 | 41.11 | -7.5% | -2.4% | 3.24 / 3.24 |
| exp | 0.5 | 2 | 0.496 | 0.495 | 0.83 | **21.26** | 1.27 | 21.27 | 21.27 | -0.1% | -0.1% | 0.96 / 0.96 |
| exp | 0.7 | 2 | 0.676 | 0.675 | 0.85 | **30.92** | 3.78 | 31.84 | 31.32 | -2.9% | -1.3% | 1.95 / 1.95 |
| exp | 0.8 | 2 | 0.771 | 0.772 | 0.87 | **43.41** | 7.89 | 44.25 | 44.40 | -1.9% | -2.2% | 3.17 / 3.17 |
| exp | 0.9 | 2 | 0.855 | 0.861 | 0.87 | **61.06** | 9.47 | 70.17 | 63.40 | -13.0% | -3.7% | 4.91 / 4.91 |
| h2 | 0.5 | 2 | 0.499 | 0.494 | 3.42 | **35.59** | 6.12 | 36.20 | 35.88 | -1.7% | -0.8% | 1.59 / 1.59 |
| h2 | 0.7 | 2 | 0.651 | 0.648 | 3.27 | **51.23** | 11.35 | 52.68 | 52.66 | -2.7% | -2.7% | 3.19 / 3.19 |
| h2 | 0.8 | 2 | 0.765 | 0.767 | 3.44 | **90.79** | 30.40 | 89.41 | 93.76 | +1.5% | -3.2% | 6.51 / 6.51 |
| h2 | 0.9 | 2 | 0.846 | 0.846 | 3.36 | **121.71** | 28.37 | 135.01 | 125.53 | -9.8% | -3.0% | 9.93 / 9.93 |

## 2. Verificación del generador (llegadas de Poisson, atraso y errores HTTP)

- **Errores HTTP totales en toda la serie:** `0`.
- **Atraso del event loop al enviar (`atraso_envio`):** media = **0.113 ms**, p95 medio = **0.682 ms**.
- **Regularidad de interllegadas ($c_a^2$, ideal = 1.00 para Poisson):** media = **1.000** (rango `0.946`–`1.045`).
- **Costo fijo real $s_0$ de `api1` bajo carga (desde cgroup):** media = **0.708 ms** (vs `1.12 ms` en H1 sin carga).
- **Acuerdo de utilización por dos caminos (`|ρ_pedidos − ρ_cgroup|`):** diferencia media = **0.0030**.

## 3. Distribución del tiempo de respuesta $T$ ($\rho_{\text{cfg}} = 0.7$)

| Dist. | Media (ms) | Mediana p50 (ms) | p95 (ms) | p99 (ms) |
| :--- | ---: | ---: | ---: | ---: |
| det | 21.92 | 17.78 | 48.47 | 73.68 |
| exp | 30.91 | 21.89 | 88.72 | 143.84 |
| h2 | 51.23 | 20.63 | 192.80 | 313.98 |
