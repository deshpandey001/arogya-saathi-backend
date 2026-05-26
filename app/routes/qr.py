from fastapi import APIRouter

from app.services.qr_service import (
    QRService
)

from app.services.storage_service import (
    StorageService
)

router = APIRouter()

qr_service = QRService()
storage_service = StorageService()


@router.get("/generate-qr/{health_id}")
def generate_qr(
    health_id: str
):

    result = qr_service.generate_qr(
        health_id
    )

    return result


@router.get("/doctor-view/{health_id}")
def doctor_view(
    health_id: str
):

    records = storage_service.get_patient_records(
        health_id
    )

    return {
        "health_id": health_id,
        "records": records
    }