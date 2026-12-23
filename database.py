import os
import sys
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    genre = Column(String)
    month = Column(Integer)
    pages = Column(Integer)
    hours = Column(Float)
    speed = Column(Float)


def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'reading.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

GENRES = ['Фантастика', 'Детектив', 'Роман', 'Классика', 'Научпоп']
