import os
import sys
import time
from contextlib import asynccontextmanager
import anyio
from fastapi import FastAPI, Response

#Lee variable de entorno que el runner pasa al contenedor pasa fifo o ps
MODO = os.getenv("MODO_SERVICIO", "fifo").lower()

# Buffer prealocado de 2 MB para responder R bytes sin latencia de memoria
PAYLOAD_BASE = memoryview(b"A" * (2 * 1024 * 1024))


def quemar_cpu(d_seg: float) -> float:
    """Consume exactamente d_seg segundos de CPU real usando time.thread_time()."""
#Si piden 0 segundos (calibración en H1), no hagas nada y salí al toque
 if d_seg <= 0.0:
        return 0.0
    inicio = time.thread_time()      #Anota la marca de arranque leyendo el reloj interno del hilo en el kernel de Linux
    x = 1.000001

    #Repetí hasta cumplir el tiempo
    while True:
        # ~100 operaciones (~5-10 us) para no saturar llamadas al reloj del hilo
        for _ in range(100):
            x = (x * 1.000003) % 1000.0 + 0.000001
        transcurrido = time.thread_time() - inicio #Mirá cuánto marcó tu reloj; si ya llegaste, frená
        if transcurrido >= d_seg:
            return transcurrido


def armar_respuesta(r_bytes: int, t_in: float, t_start: float, t_end: float, cpu_sec: float) -> Response:
    #Tope de seguridad: asegura que el tamaño pedido esté entre 0 y 2 MB
    r = max(0, min(r_bytes, len(PAYLOAD_BASE)))

    #Escribe la "etiqueta de seguimiento" (cabeceras HTTP) con todos los datos para el CSV
    headers = {
        "X-Arrival-Ts": f"{t_in:.9f}",	 #Hora exacta en que entró al handler
        "X-Start-Ts": f"{t_start:.9f}",	 #Hora en que empezó a quemar CPU
        "X-End-Ts": f"{t_end:.9f}",	 #Hora en que terminó de quemar CPU
        "X-Cpu-Sec": f"{cpu_sec:.9f}",	 #Segundos reales de reloj de ajedrez quemados
        "X-Modo": MODO,			 #Confirma si corrió como "fifo" o "ps"
        "X-Server": os.uname().nodename, #Firma qué contenedor atendió (ej: "api1", "api3")
    }
    #Corta 'r' bytes del bloque ya preparado, pega la etiqueta y despacha la respuesta HTTP
    return Response(content=bytes(PAYLOAD_BASE[:r]), media_type="application/octet-stream", headers=headers)


@asynccontextmanager
async def lifespan(app: FastAPI):
    if MODO == "ps":
        # Quantum de cambio de hilos de 1 ms + ampliación del threadpool (defecto=40)
        sys.setswitchinterval(0.001)
        limiter = anyio.to_thread.current_default_thread_limiter()
        limiter.total_tokens = 256
    yield #Antes del yiel corre una vez al prender, despues se toma si es fifo o ps


app = FastAPI(lifespan=lifespan)

if MODO == "ps":
    @app.get("/t")
    def atender_ps(d: float = 0.01, r: int = 1024):
        t_in = time.perf_counter()
        t_start = time.perf_counter()
        cpu_sec = quemar_cpu(d)
        t_end = time.perf_counter()
        return armar_respuesta(r, t_in, t_start, t_end, cpu_sec)
else:
    @app.get("/t")
    async def atender_fifo(d: float = 0.01, r: int = 1024):
        t_in = time.perf_counter()
        t_start = time.perf_counter()
        cpu_sec = quemar_cpu(d)
        t_end = time.perf_counter()
        return armar_respuesta(r, t_in, t_start, t_end, cpu_sec)
