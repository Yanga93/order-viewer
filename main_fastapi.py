from fastapi import FastAPI
from app.routes_api import api_router

app = FastAPI(title="Order Viewer API")
app.include_router(api_router)
