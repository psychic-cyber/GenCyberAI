
from backend.app.database.base import Base
from backend.app.database.session import engine

# Import models so SQLAlchemy registers all tables.
import backend.app.models  # noqa: F401


def init_db() -> None:
    """Create GenCyberAI database tables if they do not exist."""
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("GenCyberAI database tables initialized successfully.")
