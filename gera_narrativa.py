import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

# Prompt fixo (você pode variar esse texto para gerar versões diferentes)
prompt = (
    "Crea una narrativa intensa, con lenguaje místico y exageradamente esotérico, como si fuera un mensaje cósmico o espiritual enviado directamente al espectador. La narrativa debe durar más de 61 segundos al ser leída, idealmente entre 60 y 65 segundos. Puede incluir referencias a astrología, energías, despertares espirituales, cambios de frecuencia, nuevos comienzos, alineación universal, señales del destino y transformación interior. El tono debe ser profundo e hipnótico. Es obligatorio incluir llamados a la acción como “dale like a este video”, “sígueme ahora” o “comparte esto con quien lo necesite”, integrados de forma natural al inicio o en la mitad del mensaje. Usa frases cortas, rítmicas y emocionalmente impactantes. Evita saltos de línea, guiones, emojis o cualquier formato visual. La respuesta debe ser continua, en una sola línea de texto. Idioma de salida: español. Disparador psicológico principal: Amor próprio e autoestima. Solo genera la narrativa. No expliques nada."
)

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

body = {
    "model": "deepseek/deepseek-r1-0528-qwen3-8b:free",
    "temperature": 0.9,  # mais criatividade (padrão: 1.0)
    "messages": [
        {"role": "user", "content": prompt}
    ]
}

response = requests.post(URL, headers=headers, json=body)

if response.status_code == 200:
    narrativa = response.json()["choices"][0]["message"]["content"].strip()
    print("Narrativa gerada:")
    print(narrativa)
    
    # Salvar sobrescrevendo textos.py
    saida_path = os.path.join(os.path.dirname(__file__), "textos.py")
    with open(saida_path, "w", encoding="utf-8") as f:

        f.write("narrativas = {\n")
        f.write(f'    "padrao": """{narrativa}"""\n')
        f.write("}\n")
    print("\n✔ Narrativa salva em 'textos.py' com sucesso!")

else:
    print("Erro ao gerar narrativa:")
    print(response.status_code, response.text)
