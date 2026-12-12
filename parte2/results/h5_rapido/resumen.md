# Resultados — H5: Balanceo de carga con HAProxy ($K = 4$ servidores FIFO)

Directorio analizado: `/home/unrc/labFinal_trafico/results/h5_rapido`

## 1. Comparación de políticas frente a M/M/4 (Erlang C) y M/M/1 independiente

| $\rho$ nom. | Política | $\rho_{\text{ped}}$ | $\rho_{\text{cgroup}}$ | Índice Jain CPU | M/M/4 teór. (ms) | Sim. traza (ms) | Medido (ms) | IC 95% (ms) | M/M/1 teór. (ms) | p95 (ms) | p99 (ms) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.50 | `central` | 0.507 | 0.588 | 0.9999 | 11.08 | 11.02 | **14.33** | nan | 20.59 | 36.78 | 55.08 |
| 0.50 | `leastconn` | 0.486 | 0.559 | 1.0000 | 10.61 | 10.78 | **14.73** | nan | 19.14 | 38.13 | 60.20 |
| 0.50 | `random2` | 0.521 | 0.585 | 0.9902 | 11.35 | 13.83 | **19.57** | nan | 21.49 | 53.14 | 76.24 |
| 0.50 | `roundrobin` | 0.520 | 0.589 | 0.9997 | 11.17 | 15.28 | **19.63** | nan | 21.12 | 56.32 | 82.95 |
| 0.50 | `random` | 0.504 | 0.568 | 0.9672 | 11.01 | 18.80 | **27.27** | nan | 20.36 | 77.83 | 117.47 |
| 0.70 | `central` | 0.719 | 0.808 | 1.0000 | 14.28 | 13.33 | **21.47** | nan | 36.12 | 52.43 | 72.51 |
| 0.70 | `leastconn` | 0.693 | 0.773 | 1.0000 | 13.53 | 13.71 | **21.48** | nan | 32.91 | 56.48 | 84.49 |
| 0.70 | `random2` | 0.707 | 0.789 | 0.9969 | 14.03 | 18.25 | **28.56** | nan | 34.83 | 72.84 | 98.69 |
| 0.70 | `roundrobin` | 0.724 | 0.798 | 0.9997 | 14.56 | 21.12 | **34.98** | nan | 37.09 | 99.53 | 128.79 |
| 0.70 | `random` | 0.706 | 0.780 | 0.9776 | 13.97 | 28.34 | **78.90** | nan | 34.64 | 255.93 | 325.04 |
| 0.85 | `central` | 0.840 | 0.961 | 1.0000 | 20.65 | 15.82 | **270.91** | nan | 63.07 | 441.42 | 465.58 |
| 0.85 | `leastconn` | 0.838 | 0.928 | 1.0000 | 20.25 | 17.97 | **52.12** | nan | 61.66 | 123.75 | 171.50 |
| 0.85 | `random2` | 0.861 | 0.934 | 0.9993 | 23.00 | 24.61 | **70.12** | nan | 72.68 | 166.03 | 251.40 |
| 0.85 | `roundrobin` | 0.868 | 0.926 | 0.9999 | 23.72 | 28.63 | **169.15** | nan | 75.71 | 489.82 | 568.41 |
| 0.85 | `random` | 0.881 | 0.850 | 0.9748 | 26.63 | 39.51 | **1123.63** | nan | 86.95 | 3167.50 | 3303.67 |

## 2. Verificación del ordenamiento teórico y significancia estadística

- **$\rho = 0.50$:** orden observado: central (14.33 ms) < leastconn (14.73 ms) < random2 (19.57 ms) < roundrobin (19.63 ms) < random (27.27 ms) (Kruskal-Wallis $H = 63.76$, $p = 0.0000$).
- **$\rho = 0.70$:** orden observado: central (21.47 ms) < leastconn (21.48 ms) < random2 (28.56 ms) < roundrobin (34.98 ms) < random (78.90 ms) (Kruskal-Wallis $H = 67.25$, $p = 0.0000$).
- **$\rho = 0.85$:** orden observado: leastconn (52.12 ms) < random2 (70.12 ms) < roundrobin (169.15 ms) < central (270.91 ms) < random (1123.63 ms) (Kruskal-Wallis $H = 69.18$, $p = 0.0000$).

## 3. Lectura física de las políticas de balanceo

- **Cola central (`central`, `maxconn 1`) vs. colas independientes:** Al limitar cada servidor a 1 pedido activo en HAProxy, ningún servidor queda ocioso mientras haya pedidos esperando en otro backend, aproximando la cota inferior **M/M/4 (Erlang C)**.
- **`leastconn` y `random(2)` (*Power of Two Choices*):** Aprovechan el estado instantáneo de ocupación de los servidores para evitar enviar pedidos a backends congestionados, reduciendo drásticamente la cola respecto de `random` (especial impacto en `p95` y `p99`).
- **`roundrobin` vs. `random`:** `roundrobin` regulariza el proceso de llegadas a cada servidor (aproximando arribos Erlang-$E_4$ de menor varianza que Poisson), ubicándose por debajo de `random`, que reparte sin memoria y equivale a $K = 4$ colas M/M/1 independientes.
