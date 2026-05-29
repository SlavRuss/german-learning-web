import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("GIGACHAT_TOKEN")

if token:
    print(f"Токен есть: {token[:20]}...")
else:
    print("ТОКЕН ОТСУТСТВУЕТ! GigaChat не будет работать")