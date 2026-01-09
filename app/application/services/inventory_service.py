from typing import List

from app.domain.models.inventory import InventoryItem
from app.domain.repositories.inventory_repo import InventoryRepository


class InventoryService:

    def __init__(self, repository: InventoryRepository):
        self.repository = repository

    def get_inventory(self) -> List[InventoryItem]:
        return self.repository.get_inventory()
