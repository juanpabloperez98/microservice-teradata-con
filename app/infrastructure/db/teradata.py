import teradatasql
from app.core.config import settings


class TeradataConnection:

    def get_connection(self):
        return teradatasql.connect(
            host=settings.TERADATA_HOST,
            user=settings.TERADATA_USER,
            password=settings.TERADATA_PASSWORD,
            database=settings.TERADATA_DATABASE
        )
