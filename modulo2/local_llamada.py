# local_llamada.py
import os

from openai import OpenAI

# Mismo código del módulo 1: solo cambia la dirección. Ollama no pide clave, pero la librería exige una.
cliente = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

respuesta = cliente.chat.completions.create(
    model=os.environ.get("MODELO_LOCAL", "gemma3:1b"),
    temperature=0,
    messages=[
        {"role": "system", "content": "Respondes en español de Colombia, en máximo tres frases."},
        {"role": "user", "content": "¿Qué es una API y para qué sirve?"},
    ],
)

print(respuesta.choices[0].message.content)
print("Tokens usados:", respuesta.usage.total_tokens)