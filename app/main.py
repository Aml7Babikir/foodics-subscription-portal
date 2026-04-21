"""Foodics Subscription Portal — internal tool for Admin / Sales / CS personas."""
import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Ensure the project root (which contains the bundled `foodics_subscription_shared` package) is on sys.path.
_HERE = os.path.dirname(os.path.abspath(__file__))
_PROJECT = os.path.dirname(_HERE)
if _PROJECT not in sys.path:
    sys.path.insert(0, _PROJECT)

from foodics_subscription_shared.seed import seed as seed_catalog
seed_catalog()

from app.api import catalog, subscriptions, salesforce

app = FastAPI(title="Foodics Subscription Portal", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

app.include_router(catalog.router, prefix="/api")
app.include_router(subscriptions.router, prefix="/api")
app.include_router(salesforce.router, prefix="/api")

STATIC_DIR = os.path.join(os.path.dirname(_HERE), "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def root():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/health")
def health():
    return {"ok": True, "app": "subscription-portal"}
