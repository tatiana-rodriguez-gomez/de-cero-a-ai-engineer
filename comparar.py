# Comparación de respuestas a la misma pregunta a diferentes modelos
import os

from openai import OpenAI

cliente = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

# Lista con los dos modelos utilizados 
MODELOS = [
    "baidu/ernie-5.5-flash-preview:free",
    "nvidia/nemotron-3.5-lightning:free",
]

# Pregunta para los dos modelos: ¿Qué es un punto cuántico?
SISTEMA = "Respondes en español de Colombia, en máximo tres frases."
PREGUNTA = "¿Qué es un punto cuántico?"

# Recorrer la lista y guardar cada respuesta
resultados = []

for modelo in MODELOS:
    respuesta = cliente.chat.completions.create(
        model=modelo,
        temperature=0,
        messages=[
            {"role": "system", "content": SISTEMA},
            {"role": "user", "content": PREGUNTA},
        ],
    )

    resultados.append({
        "modelo": modelo,
        "texto": respuesta.choices[0].message.content,
        "tokens": respuesta.usage.total_tokens,
    })

    print(f"Respuesta generada: {modelo} ({respuesta.usage.total_tokens} tokens)")

# Respuestas.md
with open("respuestas.md", "w", encoding="utf-8") as archivo:
    archivo.write(f"# Pregunta\n\n{PREGUNTA}\n\n")
    for r in resultados:
        archivo.write(f"## {r['modelo']}\n\n")
        archivo.write(f"{r['texto']}\n\n")
        archivo.write(f"*Tokens usados: {r['tokens']}*\n\n")

print("Archivo respuestas.md creado.")
