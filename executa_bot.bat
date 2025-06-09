@echo off
cd /d C:\Users\Gio.S\bot_video
call .venv310\Scripts\activate.bat
python gera_narrativa.py
python main.py
pause