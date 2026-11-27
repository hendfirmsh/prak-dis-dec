from typing import List
from fastapi import Depends, FastAPI
from sqlmodel import Field, Session, SQLModel, create_engine, select
from sqlalchemy import Column, CHAR, VARCHAR

class Inventaris(SQLModel, table=True):
    __tablename__ = "inventaris"

    id: int | None = Field(default=None, primary_key=True)
    kode: str = Field(
        sa_column=Column(CHAR(5), nullable=False)
    )
    nama: str = Field(
        sa_column=Column(VARCHAR(100), nullable=False)
    )
    tersedia: bool
    harga: float

engine = create_engine("sqlite:///inventaris.db")

SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

app = FastAPI()

@app.get("/inventaris/", response_model=List[Inventaris])
def read_inventaris(session: Session = Depends(get_session)):
    statement = select(Inventaris)
    results = session.exec(statement).all()
    return results