from fastapi import APIRouter

from app.services.fhir_service import FHIRService

router = APIRouter()

fhir_service = FHIRService()


@router.post("/generate-fhir")
def generate_fhir(
    entities: dict
):

    bundle = fhir_service.generate_bundle(
        entities
    )

    return bundle