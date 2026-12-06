@echo off
echo Install Ollama for Windows from https://ollama.com/download/windows
echo After installation, open Ollama and return here.
where ollama >nul 2>nul
if errorlevel 1 (
  echo Ollama command not found. Install Ollama, reopen this terminal, and retry.
  pause
  exit /b 1
)
ollama pull qwen2.5:3b
ollama list
pause
