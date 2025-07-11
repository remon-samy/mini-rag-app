from fastapi import FastAPI , APIRouter
import os



base_router = APIRouter(
    prefix='/api/v1',
    tags=['Api_v1'],
)

@base_router.get("/")
async def welcome():
    app_name = os.getenv('APP_NAME', 'Mini RAG Application')
    app_version = os.getenv('APP_VERSION', '1.0.0')
    return {
        'message': 'Remon     Welcome to the Mini RAG App , Nice meet you !',
        'app_name': app_name,
        'app_version': app_version,
    }