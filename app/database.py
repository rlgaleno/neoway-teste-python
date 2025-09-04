from sqlalchemy import create_engine, Column, String, Float, Date, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/etl_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Dados(Base):
    __tablename__ = "dados"

    id = Column(Integer, primary_key=True, index=True)
    emitente = Column(String, index=True)
    documento = Column(String)
    contrato = Column(String)
    categoria = Column(String)
    qtdNota = Column(Integer)
    fatura = Column(String)
    valor = Column(Float)
    data_compra = Column(Date)
    data_pagamento = Column(Date)

Base.metadata.create_all(bind=engine)
