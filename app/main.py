from fastapi import FastAPI
from app.api.v1.inventory import router as inventory_router

app = FastAPI(title="Teradata Inventory API")

app.include_router(inventory_router)
