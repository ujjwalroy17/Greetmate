from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase , Mapped, mapped_column
from sqlalchemy import Integer, String , DateTime , Date , func

class Base(AsyncAttrs, DeclarativeBase):
    pass

class  Contact(Base):
    __tablename__ = "contacts"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    phone_number : Mapped[str] = mapped_column(String(15),unique=True)
    birthday : Mapped[Date] = mapped_column(Date, nullable=True)
    created_at : Mapped[DateTime] = mapped_column(DateTime(timezone=True),server_default=func.now())