from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL-encoded password
DB_USER = "order_user"
DB_PASSWORD = "Str0ngP%40ssw0rd123%21"  # '@' -> %40, '!' -> %21
DB_HOST = "localhost"
DB_NAME = "orders_db"

# SQLAlchemy connection string
DB_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

# Create engine
engine = create_engine(DB_URL, echo=True, future=True)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()
