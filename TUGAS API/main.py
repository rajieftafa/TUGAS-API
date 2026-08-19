from fastapi import FastAPI

from database import (
    Base,
    engine
)

from routers import (
    dosen,
    mahasiswa,
    training
)


# ============================================================
# MEMBUAT TABEL DATABASE
# ============================================================

Base.metadata.create_all(
    bind=engine
)


# ============================================================
# APLIKASI FASTAPI
# ============================================================

app = FastAPI(

    title="Sistem Penawaran Training",

    description=(
        "Backend sistem penawaran "
        "kelas/training dari dosen "
        "kepada mahasiswa"
    ),

    version="1.0.0"
)


# ============================================================
# HALAMAN UTAMA
# ============================================================

@app.get("/")
def root():

    return {
        "message": (
            "API Sistem Penawaran "
            "Training berhasil dijalankan"
        )
    }


# ============================================================
# REGISTER ROUTER
# ============================================================

app.include_router(
    dosen.router
)

app.include_router(
    mahasiswa.router
)

app.include_router(
    training.router
)