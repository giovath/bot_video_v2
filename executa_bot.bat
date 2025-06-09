@echo off
cd /d C:\Users\Gio.S\bot_video
call venv\Scripts\activate.bat
python gera_narrativa.py
python main.py
pause