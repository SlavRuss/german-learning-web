# scripts/build_backend.sh
#!/bin/bash
cd backend
pip install pyinstaller
pyinstaller --onefile \
    --name backend \
    --add-data "data:data" \
    --add-data "german_learning.db:." \
    --hidden-import=uvicorn \
    --hidden-import=uvicorn.loops \
    --hidden-import=uvicorn.loops.auto \
    --hidden-import=uvicorn.protocols \
    --hidden-import=uvicorn.protocols.http \
    --hidden-import=uvicorn.protocols.http.auto \
    --hidden-import=uvicorn.protocols.websockets \
    --hidden-import=uvicorn.protocols.websockets.auto \
    --hidden-import=uvicorn.lifespan \
    --hidden-import=uvicorn.lifespan.on \
    electron_launcher.py