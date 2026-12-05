
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class Task(Base):

    # Database table name
    __tablename__ = "tasks"

    # Table columns
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        String(500),
        default=""
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        default="Medium"
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="Pending"
    )
