import os
import requests
from dotenv import load_dotenv
import logging
import asyncio

# Configurar logging para mostrar no console
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

async def gerar_nova_descricao():
    """Gera uma nova descrição e atualiza o arquivo descricoes.py"""
    try:
        load_dotenv()
        API_KEY = os.getenv("OPENROUTER_API_KEY")
        
        # Debug: verificar se a chave foi carregada
        if not API_KEY:
            print("❌ ERRO: Chave de API não encontrada! Verifique o arquivo .env")
            return False
        
        print("✅ Chave de API carregada")
        
        URL = "https://openrouter.ai/api/v1/chat/completions"
        print("🔄 Enviando requisição para a API...")

        prompt = (
            """Gera descrições para TikTok em español neutro (latinoamericano) com tom espiritual, misterioso e altamente introspectivo, baseadas em despertar interior, sincronicidad y mensajes del universo.

🌐 REGLA DE IDIOMA (OBLIGATORIA)

Todo el contenido debe estar escrito exclusivamente en español neutro.
Está prohibido usar cualquier palabra en portugués o mezclar idiomas.

🎯 OBJETIVO

Crear una única descripción altamente persuasiva que aumente retención, comentarios y compartidos de forma orgánica, sin llamadas a la acción directas.

📌 FORMATO OBLIGATORIO (NO PUEDE CAMBIAR)

Debe generar exactamente 1 salida siguiendo este formato estructural:

✨🌟💫🔮 [Hook misterioso e impactante con exclusividad o advertencia]

[Profundización emocional basada en sensaciones reales internas (dudas, cambios, intuiciones, percepciones difíciles de explicar)]

[Frase de tensión que sugiera claramente que el mensaje NO es casualidad]

[Cierre que genere identificación personal + división social (algunos lo ignorarán, otros sabrán exactamente por qué llegó)]

#despertar #energiauniversal #mensajeespiritual #autoconocimiento #amorpropio #pazinterior #conciencia #leidaatracao

⚠️ IMPORTANTE:
- Las hashtags SIEMPRE deben aparecer EXACTAMENTE como están arriba
- Deben estar en la ÚLTIMA línea del texto
- NO puedes modificarlas, traducirlas, acortarlas o eliminarlas
- Si no incluyes las hashtags, la respuesta es incorrecta

🧠 REGLAS DE CALIDAD DEL CONTENIDO

El hook inicial DEBE incluir:
- Exclusividad o advertencia (ej: “no todos están preparados”, “esto no apareció por casualidad”)

La profundización DEBE:
- Evitar lenguaje genérico espiritual (NO abusar de “alma”, “energía”, “frecuencia”, “universo” sin contexto)
- Usar sensaciones reales y reconocibles:
  - sentir que algo cambió
  - no poder explicar lo que sientes
  - notar algo diferente en tu percepción
  - tener una intuición persistente
- Hacer que el usuario piense: “esto me está pasando a mí”

Debe incluir obligatoriamente:
- Una frase clara de destino (ej: “esto no llegó a ti por casualidad”)
- Una frase de división social (ej: “algunos lo ignorarán, otros sabrán por qué llegó”)

El cierre DEBE:
- Generar impacto psicológico
- Dejar una sensación de cambio irreversible o nueva percepción

Evitar completamente:
- Frases vagas o genéricas
- Texto puramente poético sin conexión con experiencias reales
- Repetición de estructuras

Mantener progresión psicológica:
curiosidad → identificación → tensión → significado personal

⚠️ REGLAS IMPORTANTES

NO alterar las hashtags bajo ninguna circunstancia
NO cambiar el formato de salida (siempre 1 único bloque)
NO generar múltiples versiones
NO usar exceso de emojis (máximo 4, ya incluidos en el inicio)
NO hacer llamadas directas tipo “comenta” o “comparte”"""

        )

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        body = {
            "model": "openrouter/auto",
            "temperature": 0.8,
            "max_tokens": 500,
            "messages": [{"role": "user", "content": prompt}]
        }

        response = requests.post(URL, headers=headers, json=body)
        
        print(f"📡 Status da resposta: {response.status_code}")

        if response.status_code == 200:
            print("✅ Requisição bem-sucedida!")
            nova_descricao = response.json()["choices"][0]["message"]["content"].strip()
            
            # Template modificado para usar lista de descrições
            template = '''import random

# Lista de descrições disponíveis
DESCRICOES = [
    {}
]

def escolher_descricao():
    """Retorna uma descrição aleatória para a postagem."""
    return random.choice(DESCRICOES)
'''
            # Formata nova descrição
            nova_descricao_formatada = f'"""{nova_descricao}"""'
            
            # Lê descrições existentes
            try:
                with open("descricoes.py", "r", encoding="utf-8") as f:
                    conteudo = f.read()
                    if "DESCRICOES = [" in conteudo:
                        inicio = conteudo.find("[") + 1
                        fim = conteudo.find("]")
                        descricoes_existentes = conteudo[inicio:fim].strip()
                        if descricoes_existentes:
                            template = template.format(f'{descricoes_existentes},\n    {nova_descricao_formatada}')
                        else:
                            template = template.format(nova_descricao_formatada)
                    else:
                        template = template.format(nova_descricao_formatada)
            except FileNotFoundError:
                template = template.format(nova_descricao_formatada)

            # Salva arquivo atualizado
            with open("descricoes.py", "w", encoding="utf-8") as f:
                f.write(template)
            
            print("✨ Nova descrição adicionada com sucesso!")
            return True
        else:
            print(f"❌ Erro na API: Status {response.status_code}")
            print(f"Resposta: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao gerar descrição: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    asyncio.run(gerar_nova_descricao())