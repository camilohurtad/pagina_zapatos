# groq_ai.py
from groq import Groq

# PON TU API KEY AQUÍ
client = Groq(api_key="TU_API_KEY_AQUI")


def preguntar_groq(mensaje_usuario, productos):
    catalogo_texto = ""

    for p in productos:
        catalogo_texto += f"- {p.nombre} | Marca: {p.marca} | Genero: {p.genero} | Precio: {p.precio}\n"

    prompt = f"""
Eres un asistente experto en ventas de zapatos deportivos.
Responde en español.
Recomienda zapatos usando el catálogo.

Catálogo:
{catalogo_texto}

Pregunta del usuario:
{mensaje_usuario}
"""

    respuesta = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=250
    )

    return respuesta.choices[0].message.content