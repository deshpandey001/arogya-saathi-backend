from fastapi import APIRouter
from app.services.supabase_service import supabase

router = APIRouter()

@router.get("/test-db")
def test_db():

    data = supabase.table("users").select("*").execute()

    return data.data