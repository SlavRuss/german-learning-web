from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
import os
import logging

from backend.utils.console_utf8 import setup_utf8_console

setup_utf8_console()

from backend.database import init_db
from backend.routers import auth, lessons, words, adult, phrases, ai_lessons, translator, blitz
from backend.services.ollama_manager import ollama_manager

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

init_db()

class NoCacheMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response

app = FastAPI(
    title="Deutscher Freund",
    description="German language learning web application",
    version="1.0.0"
)

app.add_middleware(NoCacheMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(lessons.router)
app.include_router(words.router)
app.include_router(adult.router)
app.include_router(phrases.router)
app.include_router(ai_lessons.router)
app.include_router(blitz.router)
app.include_router(translator.router)

frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

@app.on_event("startup")
async def startup_event():
    print("\n" + "_"*25)
    print("Starting Deutscher Freund")
    print("_"*25)
    
    if not ollama_manager.ensure_ollama_ready():
        print("\nWARNING: Ollama is not ready!")
        print("   Some functions (lesson generation, word generation, translation) may not work.")
        print("   Install Ollama from https://ollama.com/download\n")
    else:
        print("All systems ready\n")

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "message": "Deutscher Freund API is running!"}