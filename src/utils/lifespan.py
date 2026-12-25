from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from ..model import Base
from ..service import PasswordService, AdminService
from ..repo import AdminRepo, UnitOfWork
from ..core import db_manage, settings


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    async with db_manage.session_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with db_manage.session_factory.begin() as session:
        unit_of_work = UnitOfWork(session=session)
        admin_repo = AdminRepo(session=session)
        password_service = PasswordService()
        admin_service = AdminService(
            admin_repo=admin_repo,
            unit_of_work=unit_of_work,
            password_service=password_service,
        )
        await admin_service.create_admin(
            login=settings.admin_login,
            password=settings.admin_password,
        )
    yield
