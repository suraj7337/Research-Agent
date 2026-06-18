from ..config.settings import settings
from .db import get_connection

TABLE_NAME = settings.TABLE_NAME

class HistoryRepository:

    def save_report(self, query: str, report_path: str):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            f"""
            INSERT INTO {TABLE_NAME}
            (
                query,
                report_path
            )
            VALUES (?,?)
            """,
            (
                query,
                report_path
            )
        )

        conn.commit()
        conn.close()