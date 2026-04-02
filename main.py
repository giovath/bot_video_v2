from moviepy import VideoFileClip, concatenate_videoclips, TextClip, ImageClip, CompositeVideoClip, AudioFileClip, ColorClip
from moviepy.video import fx
import edge_tts
from gtts import gTTS
import asyncio
import time
from textos import escolher_narrativa
from descricoes import escolher_descricao
import os
from datetime import datetime
import re
import unicodedata
import ssl
import warnings

# Desabilitar avisos de SSL (para fallback se necessário)
warnings.filterwarnings('ignore', message='Unverified HTTPS request')

def salvar_descricao_txt(caminho_video):
    try:
        descricao = escolher_descricao()
        
        # Remove extensão (.mp4)
        nome_base = os.path.splitext(caminho_video)[0]
        caminho_txt = nome_base + ".txt"
        
        with open(caminho_txt, "w", encoding="utf-8") as f:
            f.write(descricao)
        
        print(f"📝 Descrição salva: {caminho_txt}")
        
    except Exception as e:
        print(f"[!] Erro ao salvar descrição: {e}")

def criar_background(imagem_path, duracao):
    """Cria o background do vídeo a partir de uma imagem"""
    try:
        if not os.path.exists(imagem_path):
            print(f"Imagem não encontrada em: {imagem_path}")
            print(f"Caminho completo tentado: {os.path.abspath(imagem_path)}")
            raise FileNotFoundError
        
        background = ImageClip(imagem_path)
        
        # Redimensiona a imagem para 1080x1920
        background = background.resized(width=1080, height=1920)
        
        # Configura a duração
        background = background.with_duration(duracao)
        
        # get_frame para verificar se a imagem foi carregada
        _ = background.get_frame(0)
        
        print(f"Imagem carregada com sucesso: {imagem_path}")
        print(f"Dimensões da imagem: {background.size}")
        
        return background
        
    except Exception as e:
        print(f"Erro detalhado ao carregar imagem: {str(e)}")
        print("Usando cor sólida como fallback")
        return ColorClip(size=(1080, 1920), color=(0, 0, 0)).with_duration(duracao)

def apply_ken_burns_effect(clip, duracao, zoom_inicial=1.0, zoom_final=1.15):
    """
    Aplica um suave efeito de zoom ao clip (Ken Burns simplificado)
    Sem pan horizontal/vertical - apenas zoom centrado para evitar cortes
    
    Args:
        clip: clip de vídeo/imagem
        duracao: duração do efeito
        zoom_inicial: escala inicial (padrão 1.0)
        zoom_final: escala final (padrão 1.15)
    """
    def zoom_effect(t):
        # Zoom progressivo suave
        return zoom_inicial + (zoom_final - zoom_inicial) * (t / duracao)
    
    # Aplica zoom resizando, mantém posição centralizada
    clip = clip.resized(zoom_effect)
    clip = clip.with_position('center')
    
    return clip
    
# Texto com encoding UTF-8
texto = escolher_narrativa()
palavras = texto.split()

# Função assíncrona para gerar o áudio
async def generate_speech():
    print("Gerando áudio com Edge TTS...")
    print("=" * 60)
    
    max_tentativas = 5
    tentativa_sem_ssl = False
    
    for tentativa in range(max_tentativas):
        try:
            print(f"  Tentativa {tentativa + 1}/{max_tentativas}...")
            
            # Na 4ª tentativa, tenta desabilitar verificação SSL
            if tentativa >= 3 and not tentativa_sem_ssl:
                print("  [!] Tentando desabilitar verificacao SSL...")
                tentativa_sem_ssl = True
                # Criar contexto SSL que não verifica certificados
                ssl_context = ssl.create_default_context()
                ssl_context.check_hostname = False
                ssl_context.verify_mode = ssl.CERT_NONE
            else:
                ssl_context = None
            
            communicate = edge_tts.Communicate(
                text=texto,
                voice="es-MX-DaliaNeural",
                rate="+0%",
                volume="+0%"
            )
            
            # Salva com timeout
            await asyncio.wait_for(communicate.save("audio.mp3"), timeout=60.0)
            print("[OK] Audio gerado com sucesso com Edge TTS!")
            print("=" * 60)
            return True
            
        except asyncio.TimeoutError:
            print(f"[!] Tentativa {tentativa + 1} falhou: TIMEOUT (conexao muito lenta)")
            if tentativa < max_tentativas - 1:
                delay = 3 ** tentativa  # 1s, 3s, 9s, 27s, 81s
                print(f"   Aguardando {delay}s antes de tentar novamente...")
                await asyncio.sleep(delay)
                
        except Exception as e:
            erro_tipo = type(e).__name__
            print(f"[!] Tentativa {tentativa + 1} falhou: {erro_tipo}")
            
            # Dar mais informacoes sobre erros comuns
            if "WSServerHandshakeError" in erro_tipo or "handshake" in str(e).lower():
                print("   [*] Dica: Problema de conexao WebSocket com servidor da Microsoft")
                print("      Possíveis causas:")
                print("      - Firewall/Proxy corporativo bloqueando WebSocket")
                print("      - Servidor da Microsoft temporariamente indisponível")
                print("      - Problema de rede/conectividade")
            elif "SSL" in erro_tipo or "certificate" in str(e).lower():
                print("   [*] Dica: Problema de certificado SSL")
            
            if tentativa < max_tentativas - 1:
                delay = 3 ** tentativa
                print(f"   Aguardando {delay}s antes de tentar novamente...")
                await asyncio.sleep(delay)
            else:
                print(f"\n[X] Edge TTS falhou apos {max_tentativas} tentativas.")
                print("[*] Usando gTTS como fallback...")
                print("=" * 60)
                try:
                    # Fallback para gTTS
                    print("Gerando áudio com gTTS (pode levar alguns segundos)...")
                    tts = gTTS(text=texto, lang='es', slow=False)
                    tts.save("audio.mp3")
                    print("[OK] Audio gerado com sucesso usando gTTS!")
                    print("=" * 60)
                    return True
                except Exception as gtts_error:
                    print(f"[X] Erro ao gerar audio com gTTS: {gtts_error}")
                    print("=" * 60)
                    return False
    
    return False

# Gera o áudio
sucesso_audio = asyncio.run(generate_speech())
if not sucesso_audio:
    print("[X] Falha fatal ao gerar audio. Abortando.")
    exit(1)


audio_clip = AudioFileClip("audio.mp3")
duracao_total = audio_clip.duration

print(f"Duracao total do audio: {duracao_total:.2f}s")
print(f"Total de palavras: {len(palavras)}")

def remover_pontuacao(texto):
    return ''.join(
        c for c in texto
        if not unicodedata.category(c).startswith('P')
    )

# Filtra palavras vazias ANTES de processar
palavras_filtradas = []
palavras_indices = []  # Indices das palavras nao-vazias

for i, palavra in enumerate(palavras):
    palavra_visivel = remover_pontuacao(palavra)
    if palavra_visivel.strip():  # So adiciona se nao for vazia
        palavras_filtradas.append(palavra_visivel)
        palavras_indices.append(i)

print(f"Palavras apos filtro: {len(palavras_filtradas)}")

# ALGORITMO INTELIGENTE DE SINCRONIZACAO
# Calcula peso de cada palavra baseado em:
# - Numero de caracteres
# - Presenca de pontuacao (pause)
pesos = []
for i, palavra_original in enumerate([palavras[idx] for idx in palavras_indices]):
    palavra_visivel = palavras_filtradas[i]
    
    # Peso base: 1 caractere = 1 unidade
    peso = len(palavra_visivel)
    
    # Bonus para pontuacao (cria pause natural)
    if palavra_original.endswith(('.', '?', '!', ':')):
        peso *= 1.8  # Pause mais longa apos sentenca
    elif palavra_original.endswith((',', ';')):
        peso *= 1.3  # Pause media apos virgula
    
    # Minimo para palavras muito curtas
    peso = max(peso, 2.0)
    
    pesos.append(peso)

print(f"Peso total das palavras: {sum(pesos):.1f}")

# Calcula duracao de cada palavra proporcional ao seu peso
peso_total = sum(pesos)
duracao_por_palavra = [duracao_total * (p / peso_total) for p in pesos]

print(f"Palavra 1: '{palavras_filtradas[0]}' (peso:{pesos[0]:.1f}) | Duracao: {duracao_por_palavra[0]:.3f}s")
print(f"Verificando duracao total: {sum(duracao_por_palavra):.2f}s vs {duracao_total:.2f}s")

clips = []
current_time = 0

for i, palavra_visivel in enumerate(palavras_filtradas):
    duracao_clip = duracao_por_palavra[i]
    
    # Criacao do texto com tamanho fixo de largura
    clip = TextClip(
        text=palavra_visivel.upper(),
        size=(1080, 200),
        color='white',
        bg_color=None,
        font_size=60,
        method='caption',
        font='C:/Windows/Fonts/segoeuib.ttf',
        stroke_color='black',
        stroke_width=2
    ).with_duration(duracao_clip)

    # Cria funcao de zoom com duracao fixa
    def zoom(t, duracao=duracao_clip):
        zoom_inicial = 0.9
        zoom_final = 1.1
        return zoom_inicial + (zoom_final - zoom_inicial) * (t / duracao)

    clip = clip.resized(zoom)
    clip = clip.with_start(current_time)
    clip = clip.with_position('center')
    
    current_time += duracao_clip
    clips.append(clip)
    
    # Debug das primeiras 8 palavras
    if i < 8:
        print(f"P{i+1}: '{palavras_filtradas[i]:12s}' | Duracao: {duracao_clip:.3f}s | Peso: {pesos[i]:5.1f}")

# ========== BACKGROUND COM ROTACAO DE IMAGENS ==========
image_dir = os.path.join(os.path.dirname(__file__), "imagens_geradas")
images = [f for f in os.listdir(image_dir) if os.path.isfile(os.path.join(image_dir, f))]

if not images:
    print("ERRO: Nenhuma imagem encontrada na pasta 'imagens_geradas'")
    raise FileNotFoundError("Pasta imagens_geradas vazia")

# Define quantas imagens usar (max 5, ou total disponivel)
num_imagens_background = min(len(images), 5)
imagens_selecionadas = images[:num_imagens_background]

print(f"\nConfigurando background com {num_imagens_background} imagens...")
print(f"Imagens selecionadas: {imagens_selecionadas}")

# Duracao por imagem
duracao_por_imagem = duracao_total / num_imagens_background
tempo_transicao = 0.8  # Duracao da transicao em segundos

print(f"Duracao por imagem: {duracao_por_imagem:.1f}s")
print(f"Tempo de transicao: {tempo_transicao}s\n")

# Cria clips de background para cada imagem
background_clips = []
current_bg_time = 0

for idx, imagem_name in enumerate(imagens_selecionadas):
    caminho_imagem = os.path.join(image_dir, imagem_name)
    
    # Carrega imagem
    img_clip = ImageClip(caminho_imagem).resized(width=1080, height=1920)
    img_clip = img_clip.with_duration(duracao_por_imagem + tempo_transicao)  # Mais tempo para transicao
    
    # Aplica Ken Burns effect
    img_clip = apply_ken_burns_effect(img_clip, duracao_por_imagem + tempo_transicao)
    
    # Fade in na primeira, fade out na transicao
    if idx == 0:
        # Primeira imagem: fade in rapido
        img_clip = img_clip.with_start(current_bg_time)
        img_clip = img_clip.with_effects([fx.FadeIn(0.5)])
    else:
        # Outras imagens: fade in e fade out para transicao suave
        img_clip = img_clip.with_start(current_bg_time - tempo_transicao / 2)
        img_clip = img_clip.with_effects([fx.FadeIn(tempo_transicao / 2), fx.FadeOut(tempo_transicao / 2)])
    
    background_clips.append(img_clip)
    current_bg_time += duracao_por_imagem
    print(f"Imagem {idx + 1}: '{imagem_name}' | Inicio: {img_clip.start:.1f}s | Duracao: {img_clip.duration:.1f}s")

# Compoe todos os backgrounds
background = CompositeVideoClip(background_clips, size=(1080, 1920))
background = background.with_duration(duracao_total)

# Move a primeira imagem para utilizadas (como antes)
caminho_primeira_imagem = os.path.join(image_dir, imagens_selecionadas[0])
final_clip = CompositeVideoClip([background] + clips)

# Configura a duração exata e o áudio
final_clip = final_clip.with_duration(duracao_total)
final_clip = final_clip.with_audio(audio_clip)

# Move a imagem para a pasta de utilizadas após gerar o vídeo
from gera_imagem import move_to_used
move_to_used(caminho_primeira_imagem)

# Pasta onde quer salvar
pasta_saida = os.path.dirname(__file__)
os.makedirs(pasta_saida, exist_ok=True)

# Nome do arquivo com data/hora
nome_arquivo = datetime.now().strftime("video_%Y%m%d_%H%M%S.mp4")

# Caminho completo
caminho_saida = os.path.join(pasta_saida, nome_arquivo)

# Depois, na hora de salvar:
try:
    print(f"Iniciando escrita do vídeo em: {caminho_saida}")
    final_clip.write_videofile(caminho_saida, 
                             fps=30,
                             codec='libx264',
                             audio_codec='aac',
                             temp_audiofile="temp-audio.m4a",
                             remove_temp=True,
                             audio=True)
    print(f"Vídeo gerado com sucesso: {caminho_saida}")
    
    # 🔥 AQUI entra a geração do TXT
    salvar_descricao_txt(caminho_saida)
except Exception as e:
    print(f"Erro ao gerar vídeo: {str(e)}")
    import traceback
    traceback.print_exc()
finally:
    # Fecha os clips para liberar recursos
    try:
        audio_clip.close()
    except:
        pass
    try:
        final_clip.close()
    except:
        pass