import os
import requests
from dotenv import load_dotenv
import json
import base64
from datetime import datetime 

load_dotenv()

STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

STABILITY_URL = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
OPENAI_URL = "https://api.openai.com/v1/images/generations"

def generate_image_stability(prompt):
    print("Tentando gerar imagem com Stability AI...")
    
    headers = {
        "Authorization": f"Bearer {STABILITY_API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    
    try:
        response = requests.post(
            STABILITY_URL,
            headers=headers,
            json={
                "text_prompts": [{"text": prompt, "weight": 1}],
                "height": 1536,
                "width": 640,
                "steps": 30,
                "cfg_scale": 7.5,
                "samples": 1
            }
        )
        
        print(f"Status Stability: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if 'artifacts' in data and len(data['artifacts']) > 0:
                return base64.b64decode(data['artifacts'][0]['base64'])
        return None
            
    except Exception as e:
        print(f"Erro na Stability AI: {str(e)}")
        return None

def generate_image_openai(prompt):
    print("Tentando fallback com OpenAI...")
    
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(
            OPENAI_URL,
            headers=headers,
            json={
                "prompt": prompt,
                "n": 1,
                "size": "1024x1024",  # OpenAI suporta 1024x1024
                "response_format": "b64_json"
            }
        )
        
        print(f"Status OpenAI: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if 'data' in data and len(data['data']) > 0:
                return base64.b64decode(data['data'][0]['b64_json'])
        return None
            
    except Exception as e:
        print(f"Erro na OpenAI: {str(e)}")
        return None

def generate_image(prompt):
    # Tenta primeiro com Stability AI
    image_data = generate_image_stability(prompt)
    
    # Se falhar, tenta com OpenAI
    if image_data is None:
        print("\nFallback: Stability AI falhou, tentando OpenAI...")
        image_data = generate_image_openai(prompt)
    
    return image_data


def save_image(image_data):
    # Cria pasta de imagens se não existir
    image_dir = os.path.join(os.path.dirname(__file__), "imagens_geradas")
    os.makedirs(image_dir, exist_ok=True)
    
    # Nome do arquivo com timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image_filename = f"img_{timestamp}.png"
    image_path = os.path.join(image_dir, image_filename)
    
    # Salva a imagem
    with open(image_path, "wb") as f:
        f.write(image_data)
    
    return image_path

def move_to_used(image_path):
    used_dir = os.path.join(os.path.dirname(__file__), "imagens_utilizadas")
    os.makedirs(used_dir, exist_ok=True)
    
    filename = os.path.basename(image_path)
    new_path = os.path.join(used_dir, filename)
    
    os.rename(image_path, new_path)
    print(f"Imagem movida para: {new_path}")


if __name__ == "__main__":
    prompt = """A cosmic, mystical composition filled with glowing sacred symbols, floating crystal orbs, radiant constellations, and swirling golden energy waves. Celestial geometry patterns pulse with soft luminescence. The background features a deep starlit sky or a nebula cloud in vivid blues, purples, and golds. No humans or figures. The scene evokes themes of divine guidance, inner awakening, and universal connection. Designed with perfect symmetry, soft lighting, and a magical, ethereal atmosphere. Style: sacred geometry, astral surrealism, ultra-clean, high-resolution, generative art style. --no people, faces, animals --variation low
    """
    
    print("Iniciando geração...")
    image_data = generate_image(prompt)
    
    if image_data:
        # Usa a nova função save_image em vez de salvar diretamente
        saved_path = save_image(image_data)
        print(f"\n✔ Imagem salva em: {saved_path}")
        
        # Mostra o diretório onde foi salva para confirmação
        image_dir = os.path.join(os.path.dirname(__file__), "imagens_geradas")
        print(f"Diretório de imagens: {image_dir}")
        print(f"Arquivos na pasta: {os.listdir(image_dir)}")
    else:
        print("\n❌ Falha ao gerar imagem em ambos os serviços")