import os
import requests
from dotenv import load_dotenv
import logging

logger = logging.getLogger(__name__)

def gerar_nova_narrativa():
    """Gera uma nova narrativa e atualiza o arquivo textos.py"""
    try:
        load_dotenv()
        API_KEY = os.getenv("OPENROUTER_API_KEY")
        if not API_KEY:
            print("❌ Erro: OPENROUTER_API_KEY não configurada no .env")
            return False
        URL = "https://openrouter.ai/api/v1/chat/completions"

        prompt = """Genera un texto místico y espiritual en español, con aproximadamente 250-300 palabras.

El texto debe ser motivacional, profundo y transformador, hablando sobre:

Un cambio de vida que ya está en camino

Una oportunidad espiritual y energética única que está esperando al lector

Una transformación inevitable si se toma acción

El despertar de un nuevo ciclo de abundancia y destino

El tono debe ser:

Místico y profundo

Personal, directo y revelador

Inspirador y emocional

El texto debe despertar un interés repentino y fuerte, con frases que insinúen que:

Algo grande está a punto de suceder

El lector está en el momento exacto para cambiar su vida

Hay una recompensa universal esperándolo si da el siguiente paso

El texto debe durar al menos 1.5 minutos al ser narrado.

IMPORTANTE:

No incluir hashtags ni emojis

No usar ningún tipo de formato como asteriscos, guiones, comillas dobles, símbolos o etiquetas HTML/Markdown

El texto debe ser completamente limpio, sin símbolos de énfasis ni elementos decorativos

El texto debe fluir de forma natural como una narración hablada, sin interrupciones visuales ni técnicas.

Instrucción adicional: No utilizar formas inclusivas como (a), (x) o (e). Usa exclusivamente el masculino genérico tradicional."""

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        body = {
            "model": "deepseek/deepseek-r1-0528-qwen3-8b:free",
            "temperature": 0.8,
            "max_tokens": 1000,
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
                    inicio = conteudo.find("NARRATIVAS = [") + 14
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
    print("Iniciando geração de narrativa...")
    gerar_nova_narrativa()