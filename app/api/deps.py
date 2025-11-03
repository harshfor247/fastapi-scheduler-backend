from typing import AsyncGenerator
from app.db.session import get_db
from fastapi import Depends


async def get_db_dep():
    async for db in get_db():
        yield db