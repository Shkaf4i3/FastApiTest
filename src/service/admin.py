from ..repo import AdminRepo, UnitOfWork, transactional
from ..model import Admin
from .password import PasswordService


class AdminService:
    def __init__(
        self,
        admin_repo: AdminRepo,
        unit_of_work: UnitOfWork,
        password_service: PasswordService,
    ) -> None:
        self.admin_repo = admin_repo
        self.unit_of_work = unit_of_work
        self.password_service = password_service


    @transactional
    async def create_admin(self, login: str, password: str) -> Admin | None:
        existing_admin = await self.admin_repo.get_admin_by_login(login=login)
        if existing_admin is not None:
            return None
        hashed_password = self.password_service.get_password_hash(
            password=password.encode(encoding="utf-8"),
        )
        new_admin = Admin(login=login, password=hashed_password)
        created_admin = await self.admin_repo.create_admin(admin=new_admin)
        return created_admin
