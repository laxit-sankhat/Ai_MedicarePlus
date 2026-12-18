
from app.db.base import Base
from app.db.session import engine

# Import models so SQLAlchemy registers their tables.
from app.models import User


def init_db() -> None:
    """
    Create all registered database tables.
    """
    Base.metadata.create_all(bind=engine)
