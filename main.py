from moviepy import VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip, AudioFileClip, ColorClip
from gtts import gTTS
import time
from textos import narrativas

# Texto com encoding UTF-8
texto = narrativas["padrao"]
palavras = texto.split()

# Substitua o bloco de geração do áudio
tts = gTTS(text=texto, 
           lang='es',  # es para espanhol
           slow=False,
           tld='com.mx')  # servidor mexicano geralmente tem boa qualidade
tts.save("audio.mp3")

audio_clip = AudioFileClip("audio.mp3")
duracao_total = audio_clip.duration


# Ajuste mais preciso do tempo por palavra com compensação
tempo_medio = duracao_total / len(palavras)
fator_compensacao = 1.02

duracao_por_palavra = []
for i, palavra in enumerate(palavras):
    # Base duration
    if palavra.endswith(('.', '?', '!')):
        duracao = tempo_medio * 1.7
    elif palavra.endswith(','):
        duracao = tempo_medio * 1.3
    elif len(palavra) > 6:  # Palavras longas
        duracao = tempo_medio * 1.1
    else:
        duracao = tempo_medio * 0.9
    
    # Aplica compensação progressiva
    duracao *= (1 + (i / len(palavras)) * 0.1)
    
    duracao_por_palavra.append(duracao)

# Normaliza as durações para manter o tempo total
fator_normalizacao = duracao_total / sum(duracao_por_palavra)
duracao_por_palavra = [d * fator_normalizacao for d in duracao_por_palavra]


# Cria um clip para cada palavra
clips = []
current_time = 0
for i, palavra in enumerate(palavras):
    clip = TextClip(
        text=palavra.upper(),
        size=(720, 480),
        color='white',
        bg_color='black',
        font_size=60,
        method='caption',
        font='C:/Windows/Fonts/segoeui.ttf',
        stroke_color='green',  # Adiciona borda cinza
        stroke_width=3,  # Espessura da borda
        )
    
   
    # Define duração
    clip = clip.with_duration(duracao_por_palavra[i])
    
    # Adiciona efeito de zoom
    def zoom(t):
        # Começa com zoom 0.9 e termina em 1.1 (zoom in)
        zoom_inicial = 0.9
        zoom_final = 1.1
        return zoom_inicial + (zoom_final - zoom_inicial) * t / clip.duration
    
    clip = clip.resized(zoom)  # Aplica o efeito de zoom
    clip = clip.with_start(current_time)
    
    # Centraliza o clip (corrigido de set_position para with_position)
    clip = clip.with_position('center')
    
    current_time += duracao_por_palavra[i]
    clips.append(clip)

# Cria um fundo preto com a duração total
background = ColorClip(size=(720, 480), color=(0,0,0))
background = background.with_duration(audio_clip.duration)

# Combina o fundo com os clips de texto
final_clip = CompositeVideoClip([background] + clips)

# Configura a duração exata e o áudio
final_clip = final_clip.with_duration(duracao_total)
final_clip = final_clip.with_audio(audio_clip)

# Gera o vídeo com configurações específicas de áudio
final_clip.write_videofile("video_final.mp4", 
                          fps=24,
                          codec='libx264',
                          audio_codec='aac',
                          temp_audiofile="temp-audio.m4a",
                          remove_temp=True,
                          audio=True)  # Forçando inclusão do áudio

# Fecha os clips para liberar recursos
audio_clip.close()
final_clip.close()