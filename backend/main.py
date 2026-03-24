# Entry point for FastAPI backend.

# Initializes app, routes, middleware, and starts the server.

# backend/main.py

from fastapi import FastAPI
from backend.routes import verification

app = FastAPI()

app.include_router(verification.router, prefix="/api")

# backend/main.py

from backend.routes import fraud_detection

app.include_router(fraud_detection.router, prefix="/api")

# backend/main.py

from backend.routes import scheduling

app.include_router(scheduling.router, prefix="/api")
