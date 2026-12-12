# Resultados — H1: Caracterización del servicio HTTP

Directorio analizado: `/home/unrc/labFinal_trafico/results/h1_rapido`

## 1. Serie Demanda (`D ∈ {0, 1, 2, 5, 10, 20}` ms × `{fifo, ps}`, cupo 100 %)

| Modo | D pedido (ms) | Reps | CPU `thread_time` (ms) | Handler `srv_end−srv_start` (ms) | Resp. total (ms) | IC 95% resp (±ms) | $s_0$ CPU servidor cgroup (ms) | $c_0$ red + cliente (ms) | Errores HTTP |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fifo | 0 | 1 | 0.000 | 0.002 | 0.730 | — | 0.567 | 0.163 | 0 |
| fifo | 1 | 1 | 1.003 | 1.012 | 2.078 | — | 0.709 | 0.365 | 0 |
| fifo | 2 | 1 | 2.003 | 2.011 | 3.118 | — | 0.707 | 0.408 | 0 |
| fifo | 5 | 1 | 5.004 | 5.014 | 6.291 | — | 0.805 | 0.482 | 0 |
| fifo | 10 | 1 | 10.004 | 10.016 | 11.495 | — | 0.944 | 0.547 | 0 |
| fifo | 20 | 1 | 20.003 | 20.018 | 21.643 | — | 1.036 | 0.604 | 0 |
| ps | 0 | 1 | 0.000 | 0.004 | 1.047 | — | 0.849 | 0.198 | 0 |
| ps | 1 | 1 | 1.003 | 1.012 | 2.396 | — | 0.993 | 0.400 | 0 |
| ps | 2 | 1 | 2.003 | 2.012 | 3.521 | — | 1.064 | 0.454 | 0 |
| ps | 5 | 1 | 5.003 | 5.020 | 6.679 | — | 1.243 | 0.433 | 0 |
| ps | 10 | 1 | 10.004 | 10.024 | 11.872 | — | 1.278 | 0.590 | 0 |
| ps | 20 | 1 | 20.003 | 20.046 | 21.973 | — | 1.371 | 0.599 | 0 |

### Parámetros del modelo de servicio ($S = D + s_0$ y latencia externa $c_0$)

- **FIFO:**
  - Precisión de quema (`cpu_ms` vs `D`): pendiente = **1.00005**, intercepto = 0.0023 ms ($R^2 = 1.0000000$).
  - Respuesta total (`total_ms` vs `D`): pendiente = **1.0380**, intercepto = **0.985 ms** ($R^2 = 0.999641$); en $D = 0$: respuesta total = **0.730 ms** (dentro del handler: 0.002 ms).
  - Costo fijo en CPU del servidor ($s_0$, medido por cgroup `api1`): **0.567 ms** en $D=0$ (media global en todo $D$: **0.795 ms**).
  - Latencia fuera de la CPU del servidor ($c_0$, red + cliente `gen`): **0.428 ms**.
- **PS:**
  - Precisión de quema (`cpu_ms` vs `D`): pendiente = **1.00006**, intercepto = 0.0022 ms ($R^2 = 1.0000000$).
  - Respuesta total (`total_ms` vs `D`): pendiente = **1.0377**, intercepto = **1.342 ms** ($R^2 = 0.999491$); en $D = 0$: respuesta total = **1.047 ms** (dentro del handler: 0.004 ms).
  - Costo fijo en CPU del servidor ($s_0$, medido por cgroup `api1`): **0.849 ms** en $D=0$ (media global en todo $D$: **1.133 ms**).
  - Latencia fuera de la CPU del servidor ($c_0$, red + cliente `gen`): **0.446 ms**.

## 2. Serie Cupo CFS (`D = 10 ms`, modo `fifo`, período CFS = 10 ms)

| Cupo CPU (%) | Reps | Teórico $D/\text{cupo}$ (ms) | Handler medio (ms) | IC 95% (±ms) | Error vs teórico (%) | p50 (ms) | p95 (ms) | p99 (ms) | `nr_throttled` medio |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100% | 1 | 10.00 | 10.015 | — | +0.15% | 10.01 | 10.02 | 10.02 | 0.0 |
| 50% | 1 | 20.00 | 20.030 | — | +0.15% | 19.57 | 24.47 | 24.72 | 90.0 |
| 25% | 1 | 40.00 | 41.167 | — | +2.92% | 39.93 | 46.97 | 47.09 | 182.0 |

### Por qué aparece esa forma/cola en el handler bajo CFS

- El planificador **CFS bandwidth control** entrega una cuota cada período $P = 10\,\text{ms}$:
  - Con **100 %**: no hay recorte (`nr_throttled ≈ 0`), el pedido quema 10 ms seguidos y termina en ~10 ms.
  - Con **50 %** (cuota = 5 ms cada 10 ms): para quemar 10 ms de CPU necesita atravesar cortes de 5 ms de espera. Según en qué momento del período CFS llegue el pedido, puede sufrir 1 o 2 pausas de 5 ms (tiempo entre ~15 ms y ~20+ ms).
  - Con **25 %** (cuota = 2.5 ms cada 10 ms): cada bloque de 2.5 ms de CPU queda seguido por 7.5 ms de espera forzada (`throttling`), estirando el tiempo pared hacia ~35–45 ms y generando saltos discretos/cola en `p95` y `p99`.
