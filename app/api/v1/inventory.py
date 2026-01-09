from fastapi import APIRouter, Depends
from typing import List

from app.application.services.inventory_service import InventoryService
from app.infrastructure.repositories.inventory_repo_td import TeradataInventoryRepository
from app.domain.models.inventory import InventoryItem

router = APIRouter(prefix="/inventory", tags=["Inventory"])


def get_inventory_service():
    repository = TeradataInventoryRepository()
    return InventoryService(repository)


@router.get("/", response_model=List[InventoryItem])
def get_inventory(service: InventoryService = Depends(get_inventory_service)):
    return service.get_inventory()
