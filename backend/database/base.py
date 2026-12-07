from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

class Account(Base):
    __tablename__ = "accounts"