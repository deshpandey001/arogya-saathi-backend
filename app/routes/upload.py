from fastapi import APIRouter, UploadFile, File

from app.services.llm_service import LLMService

router = APIRouter()

llm_service = LLMService()


@router.post("/upload-prescription")
async def upload_prescription(
    file: UploadFile = File(...)
):

    image_bytes = await file.read()

    entities = llm_service.extract_medical_entities(
        image_bytes
    )

    return {
        "entities": entities
    }