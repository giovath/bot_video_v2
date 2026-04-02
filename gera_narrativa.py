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

        prompt = """Genera un texto corto en español, con tono místico, emocional y natural, diseñado para generar curiosidad, conexión y acción.

        Extensión: 80 a 110 palabras.

        El texto debe sentirse como un mensaje personal e intrigante, no como un anuncio ni como un guion estructurado.

        Debe conectar con personas que sienten que pueden mejorar su situación, avanzar en su vida o descubrir nuevas oportunidades.

        Estructura (de forma natural, sin que se note):

        * Inicio con identificación o sensación de búsqueda o cambio
        * Introducir que no es casualidad que esté viendo esto
        * Sugerir que existe algo que no todos están viendo
        * Crear contraste sutil: ignorar mantiene todo igual, actuar genera cambio
        * Hacer sentir que el mensaje es directo y personal
        * Incluir una acción simple para interactuar (comentar una palabra en mayúsculas)
        * Cerrar dejando una sensación abierta, como si faltara algo por descubrir

        Estilo:

        * Fluido como narración hablada
        * Natural y directo
        * Frases relativamente cortas
        * Sin exageración ni dramatismo excesivo
        * Sin parecer lista ni estructura técnica

        Variación obligatoria:

        Cada texto debe variar en:

        * la forma de iniciar
        * las palabras utilizadas
        * la palabra del CTA (ej: QUIERO, LISTO, AHORA, CAMBIO, RENACER)
        * la forma del cierre

        Evitar:

        * preguntas directas al usuario
        * frases motivacionales genéricas
        * lenguaje espiritual cliché
        * explicaciones largas
        * cerrar completamente la idea
        * tono de venta

        No usar hashtags, emojis, comillas ni símbolos.

        Objetivo final:

        El lector debe sentir que esto llegó a él por una razón,
        que puede perder algo si lo ignora,
        y que necesita interactuar o descubrir qué sigue."""



        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        body = {
            "model": "openrouter/auto",
            "temperature": 0.8,
            "max_tokens": 200,
            "messages": [{"role": "user", "content": prompt}]
        }

        print("Gerando narrativa com OpenRouter Auto...")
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