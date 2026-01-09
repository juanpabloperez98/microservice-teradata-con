from pydantic import BaseModel


class InventoryItem(BaseModel):
    cod_scl: str
    sku: str
    articulo_desc: str
    tipo_material: str
    cantidad: int
