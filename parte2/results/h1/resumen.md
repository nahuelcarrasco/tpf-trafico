# Resultados — H1: Caracterización del servicio HTTP

Directorio analizado: `/home/unrc/labFinal_trafico/results/h1`

## 1. Serie Demanda (`D ∈ {0, 1, 2, 5, 10, 20}` ms × `{fifo, ps}`, cupo 100 %)

| Modo | D pedido (ms) | Reps | CPU `thread_time` (ms) | Handler `srv_end−srv_start` (ms) | Resp. total (ms) | IC 95% resp (±ms) | $s_0$ CPU servidor cgroup (ms) | $c_0$ red + cliente (ms) | Errores HTTP |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fifo | 0 | 3 | 0.000 | 0.002 | 0.777 | 0.397 | 0.563 | 0.214 | 0 |
| fifo | 1 | 3 | 1.003 | 1.012 | 2.190 | 0.862 | 0.737 | 0.450 | 0 |
| fifo | 2 | 3 | 2.003 | 2.014 | 3.440 | 0.210 | 0.925 | 0.512 | 0 |
| fifo | 5 | 3 | 5.003 | 5.015 | 6.381 | 0.187 | 0.857 | 0.521 | 0 |
| fifo | 10 | 3 | 10.003 | 10.019 | 11.519 | 0.325 | 0.999 | 0.517 | 0 |
| fifo | 20 | 3 | 20.003 | 20.029 | 21.566 | 0.211 | 1.025 | 0.538 | 0 |
| ps | 0 | 3 | 0.000 | 0.003 | 1.098 | 0.120 | 0.853 | 0.245 | 0 |
| ps | 1 | 3 | 1.003 | 1.012 | 2.606 | 0.791 | 1.114 | 0.488 | 0 |
| ps | 2 | 3 | 2.003 | 2.012 | 3.519 | 0.140 | 0.996 | 0.520 | 0 |
| ps | 5 | 3 | 5.003 | 5.019 | 6.652 | 0.194 | 1.111 | 0.538 | 0 |
| ps | 10 | 3 | 10.003 | 10.028 | 11.705 | 0.301 | 1.131 | 0.570 | 0 |
| ps | 20 | 3 | 20.003 | 20.038 | 21.917 | 0.329 | 1.336 | 0.578 | 0 |

### Parámetros del modelo de servicio ($S = D + s_0$ y latencia externa $c_0$)

- **FIFO:**
  - Precisión de quema (`cpu_ms` vs `D`): pendiente = **1.00007**, intercepto = 0.0022 ms ($R^2 = 1.0000000$).
  - Respuesta total (`total_ms` vs `D`): pendiente = **1.0264**, intercepto = **1.145 ms** ($R^2 = 0.998852$); en $D = 0$: respuesta total = **0.777 ms** (dentro del handler: 0.002 ms).
  - Costo fijo en CPU del servidor ($s_0$, medido por cgroup `api1`): **0.563 ms** en $D=0$ (media global en todo $D$: **0.851 ms**).
  - Latencia fuera de la CPU del servidor ($c_0$, red + cliente `gen`): **0.459 ms**.
- **PS:**
  - Precisión de quema (`cpu_ms` vs `D`): pendiente = **1.00007**, intercepto = 0.0020 ms ($R^2 = 1.0000000$).
  - Respuesta total (`total_ms` vs `D`): pendiente = **1.0282**, intercepto = **1.404 ms** ($R^2 = 0.999221$); en $D = 0$: respuesta total = **1.098 ms** (dentro del handler: 0.003 ms).
  - Costo fijo en CPU del servidor ($s_0$, medido por cgroup `api1`): **0.853 ms** en $D=0$ (media global en todo $D$: **1.090 ms**).
  - Latencia fuera de la CPU del servidor ($c_0$, red + cliente `gen`): **0.490 ms**.

## 2. Serie Cupo CFS (`D = 10 ms`, modo `fifo`, período CFS = 10 ms)

| Cupo CPU (%) | Reps | Teórico $D/\text{cupo}$ (ms) | Handler medio (ms) | IC 95% (±ms) | Error vs teórico (%) | p50 (ms) | p95 (ms) | p99 (ms) | `nr_throttled` medio |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100% | 3 | 10.00 | 10.025 | 0.042 | +0.25% | 10.01 | 10.03 | 10.38 | 0.0 |
| 50% | 3 | 20.00 | 19.941 | 0.095 | -0.30% | 19.51 | 24.40 | 24.64 | 488.0 |
| 25% | 3 | 40.00 | 41.142 | 1.256 | +2.85% | 40.01 | 47.08 | 47.23 | 995.7 |

### Por qué aparece esa forma/cola en el handler bajo CFS

- El planificador **CFS bandwidth control** entrega una cuota cada período $P = 10\,\text{ms}$:
  - Con **100 %**: no hay recorte (`nr_throttled ≈ 0`), el pedido quema 10 ms seguidos y termina en ~10 ms.
  - Con **50 %** (cuota = 5 ms cada 10 ms): para quemar 10 ms de CPU necesita atravesar cortes de 5 ms de espera. Según en qué momento del período CFS llegue el pedido, puede sufrir 1 o 2 pausas de 5 ms (tiempo entre ~15 ms y ~20+ ms).
  - Con **25 %** (cuota = 2.5 ms cada 10 ms): cada bloque de 2.5 ms de CPU queda seguido por 7.5 ms de espera forzada (`throttling`), estirando el tiempo pared hacia ~35–45 ms y generando saltos discretos/cola en `p95` y `p99`.
