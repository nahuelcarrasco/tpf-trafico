# Resultados — H3: Cola M/G/1-PS (Processor Sharing)

Directorio analizado: `/home/unrc/labFinal_trafico/results/h3_rapido`

## 1. Insensibilidad a la distribución y comparación con M/G/1-PS

| $\rho$ nom. | Dist. | $c^2$ emp. | $\rho_{\text{ped}} = \lambda E[S]$ | $\rho_{\text{cgroup}}$ | Teórico PS $\frac{E[S]}{1-\rho}$ (ms) | Sim. traza PS (ms) | Handler medido (ms) | IC 95% (ms) | Fuera handler (ms) | Resp. total (ms) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | det | 0.00 | 0.584 | 0.577 | 27.01 | 29.82 | 21.37 | 1.96 | 9.02 | 30.39 |
| 0.5 | exp | 0.76 | 0.607 | 0.598 | 29.15 | 26.54 | 20.42 | 2.56 | 7.92 | 28.33 |
| 0.5 | h2 | 2.40 | 0.513 | 0.551 | 22.13 | 19.40 | 15.13 | 2.51 | 6.22 | 21.35 |
| 0.7 | det | 0.00 | 0.811 | 0.802 | 58.76 | 61.89 | 34.76 | 5.84 | 22.17 | 56.94 |
| 0.7 | exp | 0.82 | 0.801 | 0.800 | 55.94 | 56.20 | 36.75 | 9.45 | 24.38 | 61.11 |
| 0.7 | h2 | 3.04 | 0.808 | 0.778 | 58.98 | 58.81 | 40.28 | 10.80 | 37.16 | 77.33 |
| 0.9 | det | 0.00 | 0.967 | 0.943 | 333.46 | 309.67 | 88.14 | 15.06 | 135.98 | 224.20 |
| 0.9 | exp | 0.87 | 0.992 | 0.955 | 1322.24 | 275.93 | 92.35 | 21.98 | 230.43 | 323.38 |
| 0.9 | h2 | 2.73 | 0.971 | 0.944 | 369.07 | 194.28 | 86.23 | 16.78 | 251.00 | 337.61 |

### Verificación estadística de insensibilidad (Kruskal-Wallis sobre medias de lotes)

- **$\rho = 0.5$**: det=21.37 ms, exp=20.42 ms, h2=15.13 ms ($H = 15.03$, $p = 0.0005$).
- **$\rho = 0.7$**: det=34.76 ms, exp=36.75 ms, h2=40.28 ms ($H = 0.36$, $p = 0.8372$).
- **$\rho = 0.9$**: det=88.14 ms, exp=92.35 ms, h2=86.23 ms ($H = 0.29$, $p = 0.8667$).

## 2. Linealidad condicional $E[T \mid S]$ vs pendiente teórica $1/(1-\rho)$

| $\rho$ nom. | Dist. | Pendiente teórica $\frac{1}{1-\rho_{\text{ped}}}$ | Pendiente medida (handler) | Error pendiente (%) | $R^2$ |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 0.5 | exp | 2.54 | 2.08 | -18.3% | 0.9963 |
| 0.5 | h2 | 2.05 | 1.69 | -17.4% | 0.9995 |
| 0.7 | exp | 5.02 | 4.00 | -20.3% | 0.9973 |
| 0.7 | h2 | 5.22 | 4.27 | -18.2% | 0.9985 |
| 0.9 | exp | 121.91 | 9.56 | -92.2% | 0.9986 |
| 0.9 | h2 | 34.20 | 8.91 | -74.0% | 0.9991 |

## 3. Verificación del generador Poisson y diagnóstico de desvíos

- **Calidad de llegadas abiertas:** el percentil 95 del atraso de disparo (`t_envio - t_prog`) fue $\le 0.83\,\text{ms}$; 9/9 corridas pasan el test KS de exponencialidad ($p > 0.05$).
- **Dónde se va el tiempo si hay desvío a $\rho = 0.9$:**
  1. *Dentro del handler (`srv_end - srv_start`):* cada cambio de contexto del GIL (`sys.setswitchinterval(0.001)`) y cada llamada a `time.thread_time()` agregan overhead de planificación que crece con el número de hilos activos $N$.
  2. *Fuera del handler (`total - handler`):* en FastAPI, un endpoint síncrono `def` es despachado al *threadpool* de AnyIO/Uvicorn; a carga alta ($\rho = 0.9$), sube la latencia fuera del handler por la cola de despacho entre el *event loop* de Uvicorn y los hilos trabajadores.
