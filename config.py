import os

BASER_DIR = os.path.abspath(os.path.dirname(__name__))


class Config:

    SECRET_KEY = "clave-desarrollo"

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" +
        os.path.join(BASER_DIR, "instance", "tasks.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False