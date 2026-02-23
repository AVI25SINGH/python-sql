from database import engine
from models import Base

Base.metadata.create_all(bind=engine)

from database import SessionLocal
# from fastapi import Depends

def get_db():
    # Create a new database session (connection instance)
    # SessionLocal is the session factory we created earlier
    db = SessionLocal()

    # try block ensures proper cleanup even if error occurs
    try:
        # yield is used instead of return because this is a dependency function
        # FastAPI will inject this "db" session into your API endpoint
        yield db

    finally:
        # This block ALWAYS runs (even if exception happens)
        # It closes the database session
        # This prevents connection leaks
        db.close()
        
        
        
#         Client Request
        #      ↓
        # FastAPI Router
        #      ↓
        # Depends(get_db)
        #      ↓
        # SessionLocal() created
        #      ↓
        # yield db  ------------------
        #      ↓                     |
        # API function runs          |
        # (db.query / commit)        |
        #      ↓                     |
        # Response returned          |
        #      ↓                     |
        # finally block executes <----
        # db.close()
        #      ↓
        # Connection returned to pool
        
# SessionLocal---->A Session is:

# A workspace that manages communication between your Python code and the database.
# It:
# Sends queries
# Tracks changes
# Manages transactions
# Controls commit & rollback
# Uses connection pooling

# What Happens When You Call SessionLocal()?
# db = SessionLocal()
# Behind the scenes:
# Takes connection from engine pool
# Starts a transaction
# Creates an ORM tracking environment
# Waits for you to run queries

# Why Do We Need It?
# Because SQLAlchemy does NOT directly talk to database through models. --------->Model → Session → Engine → Database
# Engine only:
# Manages connections
# Executes raw SQL
# Session:
# Manages ORM objects
# Tracks changes
# Controls transactions