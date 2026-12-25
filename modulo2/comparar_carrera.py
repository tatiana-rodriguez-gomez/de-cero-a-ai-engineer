# comparar_local.py
import json
import sys
import urllib.request

PREGUNTAS = [
    "¿Cuál es la unidad de la dosis absorbida en el Sistema Internacional? Responde solo el nombre de la unidad.",
    "Un isótopo tiene una vida media de 8 días. ¿Qué fracción de la muestra queda después de 24 días? Responde solo la fracción.",
    "¿Cuál es la energía de un fotón de luz de 500 nm, en electronvoltios? Responde solo el número, aproximado.",
    "¿Qué radiación ionizante penetra más: alfa, beta o gamma? Responde solo una palabra.",
    "Escribe una función de Python que calcule la fracción que queda de un isótopo radiactivo, dados la vida media y el tiempo transcurrido.",
]


def preguntar(modelo: str, pregunta: str) -> dict:
    cuerpo = json.dumps({"model": modelo, "stream": False, "options": {"temperature": 0},
                         "messages": [{"role": "user", "content": pregunta}]}).encode()
    pedido = urllib.request.Request("http://localhost:11434/api/chat", data=cuerpo, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(pedido) as respuesta:
        datos = json.load(respuesta)
    segundos = datos["total_duration"] / 1e9
    tokens_por_segundo = datos["eval_count"] / (datos["eval_duration"] / 1e9)
    return {"texto": datos["message"]["content"], "segundos": segundos, "tps": tokens_por_segundo}


for modelo in sys.argv[1:]:
    resultados = [preguntar(modelo, p) for p in PREGUNTAS]
    for pregunta, r in zip(PREGUNTAS, resultados):
        print(f"\n[{modelo}] {pregunta}\n{r['texto'].strip()}")
    promedio_s = sum(r["segundos"] for r in resultados) / len(resultados)
    promedio_tps = sum(r["tps"] for r in resultados) / len(resultados)
    print(f"\n>>> {modelo}: {promedio_s:.1f} s por respuesta, {promedio_tps:.0f} tokens por segundo\n")