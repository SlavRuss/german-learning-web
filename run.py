import subprocess
import time
import sys
import threading
import signal
import os
import socket
from dotenv import load_dotenv

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.system('chcp 65001 > nul')

load_dotenv()

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('127.0.0.1', port))
            return False
        except socket.error:
            return True

class OutputFilter:
    def __init__(self, prefix):
        self.prefix = prefix
        self.use_online = False
        try:
            from backend.utils.ai_generator import USE_ONLINE_AI
            self.use_online = USE_ONLINE_AI
        except:
            pass

    def filter_line(self, line):
        if self.prefix == "[SERVER]" and "Application startup complete." in line:
            if self.use_online:
                return line.replace("Application startup complete.", "Application startup complete. +")
        return line

def print_output(process, prefix):
    filter_obj = OutputFilter(prefix)
    try:
        while True:
            line = process.stdout.readline()
            if not line:
                break
            if line:
                try:
                    decoded = line.decode('utf-8', errors='replace').strip()
                    if decoded:
                        filtered = filter_obj.filter_line(decoded)
                        print(f"{prefix} {filtered}", flush=True)
                except:
                    print(f"{prefix} [raw] {line.strip()}", flush=True)
    except Exception as e:
        print(f"{prefix} [error] {e}", flush=True)

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def run():
    print("=" * 50, flush=True)
    print("Starting Deutscher Freund", flush=True)
    print("=" * 50, flush=True)
    
    local_ip = get_local_ip()
    
    ollama_process = None
    
    if is_port_in_use(11434):
        print("\n[1/2] Ollama is already running, using existing instance...", flush=True)
    else:
        print("\n[1/2] Starting Ollama...", flush=True)
        
        env = os.environ.copy()
        env["OLLAMA_NUM_GPU"] = "1"
        env["OLLAMA_GPU_OVERHEAD"] = "256"
        env["OLLAMA_MAX_VRAM"] = "3584"
        env["OLLAMA_MMANAGER"] = "lowvram"
        env["OLLAMA_FLASH_ATTENTION"] = "true"
        env["OLLAMA_KEEP_ALIVE"] = "30m0s"
        
        ollama_process = subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=env,
            bufsize=0
        )
        
        threading.Thread(target=print_output, args=(ollama_process, "[OLLAMA]"), daemon=True).start()
        
        time.sleep(3)
    
    print("\n[2/2] Starting FastAPI server...", flush=True)
    print("\n" + "=" * 50, flush=True)
    print(f"Server started on your local network!", flush=True)
    print(f"Access from this device: http://127.0.0.1:8000", flush=True)
    print(f"Access from other devices: http://{local_ip}:8000", flush=True)
    print("Press Ctrl+C to stop", flush=True)
    print("=" * 50 + "\n", flush=True)
    
    server_env = os.environ.copy()
    
    server = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=server_env,
        bufsize=0
    )
    
    threading.Thread(target=print_output, args=(server, "[SERVER]"), daemon=True).start()
    
    def shutdown(sig, frame):
        print("\n" + "=" * 50, flush=True)
        print("Shutting down server...", flush=True)
        server.terminate()
        if ollama_process:
            print("Shutting down Ollama...", flush=True)
            ollama_process.terminate()
        print("All components stopped.", flush=True)
        print("=" * 50, flush=True)
        sys.exit(0)
    
    signal.signal(signal.SIGINT, shutdown)
    
    try:
        while True:
            time.sleep(1)
            if server.poll() is not None:
                break
    except KeyboardInterrupt:
        shutdown(None, None)

if __name__ == "__main__":
    run()