from fastapi import APIRouter

from app.services.storage_service import (
    StorageService
)

router = APIRouter()

storage_service = StorageService()


@router.post("/save-fhir/{health_id}")
def save_fhir(
    health_id: str,
    fhir_bundle: dict
):

    data = storage_service.save_fhir_record(
        health_id,
        fhir_bundle
    )

    return {
        "message": "FHIR saved successfully",
        "data": data
    }


@router.get("/timeline/{health_id}")
def get_timeline(
    health_id: str
):

    records = storage_service.get_patient_records(
        health_id
    )

    return {
        "health_id": health_id,
        "records": records
    }