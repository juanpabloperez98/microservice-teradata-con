from typing import List

from app.domain.repositories.inventory_repo import InventoryRepository
from app.domain.models.inventory import InventoryItem
from app.infrastructure.db.teradata import TeradataConnection


class TeradataInventoryRepository(InventoryRepository):

    def __init__(self):
        self.connection = TeradataConnection()

    def get_inventory(self) -> List[InventoryItem]:
        query = """
        SELECT
            COD_SCL,
            SKU,
            ArticuloDesc,
            TipoMaterial,
            Cantidad
        FROM arquitectura.wzInventarios
        WHERE CentroCosto = 'CO24'
          AND BodegaSapCD = 'TB61'
          AND SKU NOT IN (
                'TSCO064GENER0401',
                'TSCO128MULTE0102',
                'TSCO128MULTE0202',
                'TSCO128MULTE0101',
                'TSCOIDMPOSOB0101',
                'TSCOPRE128GE0102'
          )
          AND Lote = 'NUEVO'
          AND Indicador = 'Stock'
        """

        with self.connection.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)

            rows = cursor.fetchall()

            return [
                InventoryItem(
                    cod_scl=row[0],
                    sku=row[1],
                    articulo_desc=row[2],
                    tipo_material=row[3],
                    cantidad=row[4],
                )
                for row in rows
            ]
