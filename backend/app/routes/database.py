from fastapi import APIRouter

from ..config.settings import settings
from ..database.db import get_connection

router = APIRouter()

TABLE_NAME = settings.TABLE_NAME

@router.get("/history")
async def get_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"""
        SELECT *
        FROM {TABLE_NAME}
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows