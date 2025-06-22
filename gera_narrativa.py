import os
import requests
from dotenv import load_dotenv
import logging

logger = logging.getLogger(__name__)

async def gerar_nova_narrativa():
    """Gera uma nova narrativa e atualiza o arquivo textos.py"""
    try:
        load_dotenv()
        API_KEY = os.getenv("OPENROUTER_API_KEY")
        URL = "https://openrouter.ai/api/v1/chat/completions"

        prompt = """Genera un texto místico y espiritual en español, con aproximadamente 250-300 palabras.
El texto debe ser motivacional, espiritual y transformador, hablando sobre:
- Despertar espiritual
- Transformación personal
- Energía universal
- Conexión cósmica

El tono debe ser:
- Místico y profundo
- Personal y directo
- Inspirador y positivo

IMPORTANTE: El texto debe durar al menos 1.5 minutos al ser narrado.
NO incluir hashtags ni emojis."""

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        body = {
            "model": "deepseek/deepseek-r1-0528-qwen3-8b:free",
            "temperature": 0.8,
            "messages": [{"role": "user", "content": prompt}]
        }

        print("Tentando gerar narrativa com Deepseek...")
        response = requests.post(URL, headers=headers, json=body)

        if response.status_code != 200:
            print(f"Deepseek falhou (status: {response.status_code}), tentando GPT-3.5...")
            body["model"] = "openai/gpt-3.5-turbo"
            response = requests.post(URL, headers=headers, json=body)

        if response.status_code == 200:
            nova_narrativa = response.json()["choices"][0]["message"]["content"].strip()
            print("✨ Narrativa gerada com sucesso!")
            
            try:
                with open("textos.py", "r", encoding="utf-8") as f:
                    conteudo = f.read()
                    # Corrigindo a busca para ignorar o [ extra
                    inicio = conteudo.find("NARRATIVAS = [") + 13
                    fim = conteudo.rfind("]")  # Usa rfind para pegar o último ]
                    narrativas_existentes = conteudo[inicio:fim].strip()
                    # Remove o [ extra se existir
                    narrativas_existentes = narrativas_existentes.replace("[\n", "")

                nova_narrativa_formatada = f'    """{nova_narrativa}"""'
                
                # Template corrigido sem o [ extra
                novo_conteudo = f"""import random

NARRATIVAS = [
{narrativas_existentes},
    
{nova_narrativa_formatada}
]

def escolher_narrativa():
    \"\"\"Retorna uma narrativa aleatória.\"\"\"
    return random.choice(NARRATIVAS)
"""
                
                with open("textos.py", "w", encoding="utf-8") as f:
                    f.write(novo_conteudo)
                
                print("✨ Nova narrativa adicionada com sucesso!")
                return True
                
            except Exception as e:
                print(f"❌ Erro ao salvar narrativa: {e}")
                return False
        else:
            print(f"❌ Erro ao gerar narrativa. Status: {response.status_code}")
            print(f"Resposta: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao gerar narrativa: {e}")
        return False

if __name__ == "__main__":
    import asyncio
    print("Iniciando geração de narrativa...")
    asyncio.run(gerar_nova_narrativa())