# Resultados — H3: Cola M/G/1-PS (Processor Sharing)

Directorio analizado: `/home/unrc/labFinal_trafico/results/h3`

## 1. Insensibilidad a la distribución y comparación con M/G/1-PS

| $\rho$ nom. | Dist. | $c^2$ emp. | $\rho_{\text{ped}} = \lambda E[S]$ | $\rho_{\text{cgroup}}$ | Teórico PS $\frac{E[S]}{1-\rho}$ (ms) | Sim. traza PS (ms) | Handler medido (ms) | IC 95% (ms) | Fuera handler (ms) | Resp. total (ms) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | det | 0.00 | 0.560 | 0.561 | 25.56 | 25.39 | 19.08 | 4.05 | 7.09 | 26.17 |
| 0.5 | exp | 0.79 | 0.560 | 0.558 | 25.87 | 26.07 | 20.27 | 5.96 | 7.69 | 27.96 |
| 0.5 | h2 | 3.17 | 0.552 | 0.550 | 24.95 | 24.35 | 19.25 | 13.61 | 7.24 | 26.48 |
| 0.7 | det | 0.00 | 0.776 | 0.776 | 49.45 | 48.67 | 30.43 | 18.92 | 16.45 | 46.88 |
| 0.7 | exp | 0.81 | 0.788 | 0.786 | 52.47 | 51.77 | 34.32 | 10.93 | 21.85 | 56.17 |
| 0.7 | h2 | 3.27 | 0.797 | 0.796 | 56.01 | 54.98 | 38.64 | 35.09 | 34.41 | 73.04 |
| 0.9 | det | 0.00 | 0.998 | 0.986 | 92360.05 | 1295.35 | 166.20 | 387.14 | 775.29 | 941.53 |
| 0.9 | exp | 0.84 | 0.992 | 0.985 | 1408.99 | 596.89 | 115.92 | 39.26 | 644.12 | 760.15 |
| 0.9 | h2 | 3.04 | 1.014 | 0.992 | nan | 1653.75 | 197.12 | 92.95 | 4155.39 | 4353.38 |

### Verificación estadística de insensibilidad (Kruskal-Wallis sobre medias de lotes)

- **$\rho = 0.5$**: det=19.08 ms, exp=20.27 ms, h2=19.27 ms ($H = 3.67$, $p = 0.1600$).
- **$\rho = 0.7$**: det=30.44 ms, exp=34.32 ms, h2=38.63 ms ($H = 8.84$, $p = 0.0121$).
- **$\rho = 0.9$**: det=166.17 ms, exp=115.91 ms, h2=197.10 ms ($H = 20.49$, $p = 0.0000$).

## 2. Linealidad condicional $E[T \mid S]$ vs pendiente teórica $1/(1-\rho)$

| $\rho$ nom. | Dist. | Pendiente teórica $\frac{1}{1-\rho_{\text{ped}}}$ | Pendiente medida (handler) | Error pendiente (%) | $R^2$ |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 0.5 | exp | 2.27 | 2.17 | -4.6% | 0.9992 |
| 0.5 | h2 | 2.23 | 2.07 | -7.5% | 0.9997 |
| 0.7 | exp | 4.71 | 3.76 | -20.3% | 0.9989 |
| 0.7 | h2 | 4.93 | 4.05 | -17.8% | 0.9998 |
| 0.9 | exp | 125.13 | 11.00 | -91.2% | 0.9953 |
| 0.9 | h2 | -73.51 | 14.47 | -119.7% | 0.9714 |

## 3. Verificación del generador Poisson y diagnóstico de desvíos

- **Calidad de llegadas abiertas:** el percentil 95 del atraso de disparo (`t_envio - t_prog`) fue $\le 0.87\,\text{ms}$; 5/18 corridas pasan el test KS de exponencialidad ($p > 0.05$).
- **Dónde se va el tiempo si hay desvío a $\rho = 0.9$:**
  1. *Dentro del handler (`srv_end - srv_start`):* cada cambio de contexto del GIL (`sys.setswitchinterval(0.001)`) y cada llamada a `time.thread_time()` agregan overhead de planificación que crece con el número de hilos activos $N$.
  2. *Fuera del handler (`total - handler`):* en FastAPI, un endpoint síncrono `def` es despachado al *threadpool* de AnyIO/Uvicorn; a carga alta ($\rho = 0.9$), sube la latencia fuera del handler por la cola de despacho entre el *event loop* de Uvicorn y los hilos trabajadores.
