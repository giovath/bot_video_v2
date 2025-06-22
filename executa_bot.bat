@echo off
cd /d C:\Users\Giovath\bot_video
call .venv\Scripts\activate.bat
python gera_imagem.py
python gera_narrativa.py
python main.py
