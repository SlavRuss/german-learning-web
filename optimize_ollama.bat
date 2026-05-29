@echo off
title Ollama Optimized for GTX 1650
echo ========================================
echo Запуск Ollama с оптимизациями для GTX 1650
echo ========================================
echo.

set OLLAMA_NUM_GPU=1
set OLLAMA_GPU_OVERHEAD=256
set OLLAMA_MAX_VRAM=3584
set OLLAMA_MMANAGER=lowvram
set OLLAMA_FLASH_ATTENTION=true
set OLLAMA_KEEP_ALIVE=30m0s
set OLLAMA_NUM_PARALLEL=1
set OLLAMA_MAX_LOADED_MODELS=1
set OLLAMA_LOAD_TIMEOUT=30m0s

echo [OK] Переменные окружения установлены
echo [OK] Запуск Ollama...

ollama serve

pause