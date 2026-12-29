from fastapi import FastAPI
from app.api.routes import health , clients



app = FastAPI(
    title="ClientFlow API",
    description="Client and Project Management Backend",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(clients.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to ClientFlow API",
        "version": "0.1.0",
        
        }

