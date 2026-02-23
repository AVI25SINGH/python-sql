from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://username:password@localhost/testdb"

engine = create_engine(DATABASE_URL, echo=True)
# create_engine() creates a connection pool + DB connection manager.
# DATABASE_URL → tells SQLAlchemy where to connect
# echo=True → prints all SQL queries in terminal
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
    # It connects this session factory to the database engine.
)
# This creates a Session factory.
# Think of SessionLocal as a blueprint for creating DB sessions.
# Changes are NOT automatically saved.
Base = declarative_base()
# This creates a base class for all ORM models.
# It knows which database to talk to.