from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.endpoints import router as api_router
from app.api.products import router as products_router
from fastapi.responses import FileResponse

from dotenv import load_dotenv
import os

load_dotenv()

from app.database import engine, SessionLocal, Base
from app.db import seed_db

# Create Tables
Base.metadata.create_all(bind=engine)

# Seed Data
db = SessionLocal()
seed_db(db)
db.close()

app = FastAPI(title="E-commerce Intelligence System", version="1.0.0")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(api_router, prefix="/api/v1")
app.include_router(products_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return FileResponse('app/static/index.html')
