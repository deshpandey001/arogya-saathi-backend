from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

from app.routes.test_db import router as db_router
from app.routes.upload import router as upload_router
from app.routes.fhir import router as fhir_router
from app.routes.timeline import router as timeline_router
from app.routes.analytics import router as analytics_router
from app.routes.qr import router as qr_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Arogya Saathi API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(db_router)
app.include_router(upload_router)
app.include_router(fhir_router)
app.include_router(timeline_router)
app.include_router(analytics_router)
app.include_router(qr_router)

# Mount static files for QR codes
os.makedirs("qrcodes", exist_ok=True)
app.mount("/qrcodes", StaticFiles(directory="qrcodes"), name="qrcodes")


@app.get("/")
def root():
    return {
        "message": "Arogya Saathi Backend Running"
    }