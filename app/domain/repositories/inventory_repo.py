from abc import ABC, abstractmethod
from typing import List

from app.domain.models.inventory import InventoryItem


class InventoryRepository(ABC):

    @abstractmethod
    def get_inventory(self) -> List[InventoryItem]:
        pass
