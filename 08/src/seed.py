from sqlmodel import Session
from service import engine, Inventaris

data_barang = [
    Inventaris(
        kode="INV01",
        nama="Laptop",
        tersedia=True,
        harga=7500000.0
    ),
    Inventaris(
        kode="INV02",
        nama="Keyboard",
        tersedia=True,
        harga=250000.0
    ),
    Inventaris(
        kode="INV03",
        nama="Mouse",
        tersedia=False,
        harga=150000.0
    ),
    Inventaris(
        kode="INV04",
        nama="Monitor",
        tersedia=True,
        harga=1800000.0
    ),
    Inventaris(
        kode="INV05",
        nama="Headset",
        tersedia=False,
        harga=350000.0
    )
]

with Session(engine) as session:
    session.add_all(data_barang)
    session.commit()

print("Lima data inventaris berhasil dimasukkan.")