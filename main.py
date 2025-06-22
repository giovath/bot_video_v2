from moviepy import VideoFileClip, concatenate_videoclips, TextClip, ImageClip, CompositeVideoClip, AudioFileClip, ColorClip
import edge_tts
import asyncio
import time
from textos import escolher_narrativa
import os
from datetime import datetime
import re
import unicodedata

def criar_background(imagem_path, duracao):
    """Cria o background do vídeo a partir de uma imagem"""
    try:
        if not os.path.exists(imagem_path):
            print(f"Imagem não encontrada em: {imagem_path}")
            print(f"Caminho completo tentado: {os.path.abspath(imagem_path)}")
            raise FileNotFoundError
        
        background = ImageClip(imagem_path)
        
        # ImageClip usa set_duration em vez de with_duration
        background = background.with_duration(duracao)
        
        # get_frame para verificar se a imagem foi carregada
        _ = background.get_frame(0)
        
        print(f"Imagem carregada com sucesso: {imagem_path}")
        print(f"Dimensões da imagem: {background.size}")
        
        return background
        
    except Exception as e:
        print(f"Erro detalhado ao carregar imagem: {str(e)}")
        print("Usando cor sólida como fallback")
        return ColorClip(size=(1080, 1920), color=(0, 0, 0)).set_duration(duracao)
    
# Texto com encoding UTF-8
texto = escolher_narrativa()
palavras = texto.split()

# Função assíncrona para gerar o áudio
async def generate_speech():
    print("Gerando áudio com Edge TTS...")
    communicate = edge_tts.Communicate(
        text=texto,
        voice="es-MX-DaliaNeural",
        rate="+0%",
        volume="+0%"
    )
    await communicate.save("audio.mp3")
    print("Áudio gerado com sucesso!")

# Gera o áudio
asyncio.run(generate_speech())


audio_clip = AudioFileClip("audio.mp3")
duracao_total = audio_clip.duration


# Ajuste mais preciso do tempo por palavra com compensação
tempo_medio = duracao_total / len(palavras)
fator_compensacao = 1.01

duracao_por_palavra = []
for i, palavra in enumerate(palavras):
    # Base duration
    if palavra.endswith(('.', '?', '!')):
        duracao = tempo_medio * 1.8
    elif palavra.endswith(','):
        duracao = tempo_medio * 1.3
    elif len(palavra) > 6:  # Palavras longas
        duracao = tempo_medio * 1.2
    else:
        duracao = tempo_medio * 0.85
    
    # Aplica compensação progressiva
    duracao *= (1 + (i / len(palavras)) * 0.1)
    
    duracao_por_palavra.append(duracao)

# Normaliza as durações para manter o tempo total
fator_normalizacao = duracao_total / sum(duracao_por_palavra)
duracao_por_palavra = [d * fator_normalizacao for d in duracao_por_palavra]

def remover_pontuacao(texto):
    return ''.join(
        c for c in texto
        if not unicodedata.category(c).startswith('P')
    )

clips = []
current_time = 0
for i, palavra in enumerate(palavras):
    palavra_visivel = remover_pontuacao(palavra)
    
    # Criação do texto com tamanho fixo de largura
    clip = TextClip(
        text=palavra_visivel.upper(),
        size=(1080, 200),  # Largura e altura automática
        color='white',
        bg_color=None,
        font_size=60,
        method='caption',  # Mudamos para 'label' que funciona melhor com o fundo
        font='C:/Windows/Fonts/segoeuib.ttf',
        stroke_color='black',
        stroke_width=2
    ).with_duration(duracao_por_palavra[i])


    def zoom(t):
        zoom_inicial = 0.9
        zoom_final = 1.1
        return zoom_inicial + (zoom_final - zoom_inicial) * t / clip.duration

    clip = clip.resized(zoom)
    clip = clip.with_start(current_time)
    clip = clip.with_position('center')
    
    current_time += duracao_por_palavra[i]
    clips.append(clip)

# Cria um fundo preto com a duração total
#background = ColorClip(size=(1080, 1920), color=(0,0,0))
#background = background.with_duration(audio_clip.duration)

image_dir = os.path.join(os.path.dirname(__file__), "imagens_geradas")
images = os.listdir(image_dir)  # Lista arquivos na pasta
caminho_imagem = os.path.join(image_dir, images[0])  # Pega o primeiro arquivo
print(f"Verificando imagem em: {caminho_imagem}")
print(f"Diretório atual: {os.getcwd()}")
print(f"Arquivo existe? {os.path.exists(caminho_imagem)}")
background = criar_background(caminho_imagem, audio_clip.duration)
# Combina o fundo com os clips de texto
final_clip = CompositeVideoClip([background] + clips)

# Configura a duração exata e o áudio
final_clip = final_clip.with_duration(duracao_total)
final_clip = final_clip.with_audio(audio_clip)

# Move a imagem para a pasta de utilizadas após gerar o vídeo
from gera_imagem import move_to_used
move_to_used(caminho_imagem)

# Pasta onde quer salvar
pasta_saida = r'C:\Users\Giovath\bot-postagens\videos_prontos'
os.makedirs(pasta_saida, exist_ok=True)

# Nome do arquivo com data/hora
nome_arquivo = datetime.now().strftime("video_%Y%m%d_%H%M%S.mp4")

# Caminho completo
caminho_saida = os.path.join(pasta_saida, nome_arquivo)

# Depois, na hora de salvar:
final_clip.write_videofile(caminho_saida, 
                         fps=30,
                         codec='libx264',
                         audio_codec='aac',
                         temp_audiofile="temp-audio.m4a",
                         remove_temp=True,
                         audio=True)
# Fecha os clips para liberar recursos
audio_clip.close()
final_clip.close()