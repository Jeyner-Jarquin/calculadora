from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generar_triaje_ia(motivo, especie, raza):
    prompt = f"""
    Eres un asistente veterinario experto. Analiza lo siguiente:
    Mascota: {especie} ({raza})
    Motivo: {motivo}
    
    Proporciona:
    1. Prediagnóstico tentativo.
    2. Recomendaciones básicas de cuidado.
    3. Nivel de urgencia (1 al 5, donde 5 es crítico).
    
    Aviso: Este análisis es informativo y no reemplaza a un veterinario real.
    """
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content