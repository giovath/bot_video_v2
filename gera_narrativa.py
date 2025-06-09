import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

# Prompt fixo (você pode variar esse texto para gerar versões diferentes)
prompt = (
    "Escribe una narrativa corta, profunda y emocional en español, con un tono místico e inspirador. "
    "Debe hablar sobre transformación espiritual, energía interna, autoestima y despertar personal. "
    "La narrativa será narrada en voz alta, por eso no debe contener emojis ni formato de redes sociales como hashtags o llamadas robóticas. "
    "Debe tener un estilo similar a este ejemplo: "
    "‘Tu destino está a punto de revelarse, lo sientes en el aire, una energía sutil que despierta tu alma…’. "
    "Debe tener hasta 100 palabras y terminar com uma frase suave convidando a seguir el viaje espiritual."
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
