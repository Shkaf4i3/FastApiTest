from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from ..core import db_manage


async def open_session() -> AsyncGenerator[AsyncSession, None]:
    async with db_manage.session_factory() as session:
        yield session
