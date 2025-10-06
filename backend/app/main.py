# Reconcile/backend/main.py
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv() # Load variables from .env file

app = FastAPI(
    title="Reconcile Financial Analytics API",
    version="0.1.0",
    description="Backend for RBI AA-powered personal finance manager."
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Reconcile API. Status: Running"}