from fastapi import FastAPI, APIRouter
from routes import base 
app = FastAPI()
app.include_router(base.base_router)