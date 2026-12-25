from sqlalchemy.orm import DeclarativeBase


class PrettyRepr:
    def __repr__(self: "Base") -> str:
        columns_info = ", ".join(
            [
                f"{name}={repr(self.__dict__[name])}"
                for name in self.__table__.columns.keys()
            ]
        )
        return f"{self.__class__.__name__}({columns_info})"


class Base(DeclarativeBase, PrettyRepr):
    pass
