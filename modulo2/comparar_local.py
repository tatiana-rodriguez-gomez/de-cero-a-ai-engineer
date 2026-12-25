# comparar_local.py
import json
import sys
import urllib.request

PREGUNTAS = [
    "Explica qué es una base de datos relacional en dos frases.",
    "¿Cuál es la diferencia entre una lista y una tupla en Python? Responde en dos frases.",
    "Escribe una función de Python que diga si un número es primo.",
    "Resume en una frase para qué sirve Git.",
    "¿Cuánto es 17 por 23? Responde solo el número.",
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