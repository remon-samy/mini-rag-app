from fastapi import FastAPI , APIRouter
import os
from helpers.config import get_settings



base_router = APIRouter(
    prefix='/api/v1',
    tags=['Api_v1'],
)

@base_router.get("/")
async def welcome():
    
    settings = get_settings()
    app_name = settings.APP_NAME
    app_version = settings.APP_VERSION
    return {
        'message': 'Remon     Welcome to the Mini RAG App , Nice meet you !',
        'app_name': app_name,
        'app_version': app_version,
    }