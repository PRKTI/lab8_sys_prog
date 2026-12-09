from sqlalchemy import *
from sqlalchemy.orm import Session


class DBSettings():
    @staticmethod
    def get_session():
        engine = create_engine("postgresql+psycopg2://postgres:Passw0rd@localhost:5432/Sys_prog8")
        return Session(bind=engine)