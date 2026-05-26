from fastapi import APIRouter

from app.services.storage_service import (
    StorageService
)

from app.services.analytics_service import (
    AnalyticsService
)

router = APIRouter()

storage_service = StorageService()
analytics_service = AnalyticsService()


@router.get("/analytics/{health_id}")
def analytics(
    health_id: str
):

    try:
        records = storage_service.get_patient_records(
            health_id
        )

        result = analytics_service.generate_analytics(
            records
        )

        return result
    except Exception as e:
        print(f"Analytics error: {e}")
        # Return empty analytics if there's an error
        return {
            "total_visits": 0,
            "top_medicines": [],
            "top_conditions": [],
            "top_tests": []
        }