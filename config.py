import os


class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "SQLALCHEMY_DATABASE_URI",
        "postgresql://postgres:password@localhost:5432/revoshop_db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
