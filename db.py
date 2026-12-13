import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL, 
    pool_pre_ping=True,
    pool_recycle=280,
    connect_args={
        "ssl":{}
    }
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

