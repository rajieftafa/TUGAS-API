from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database import get_db

from models import Mahasiswa

from schemas import (
    MahasiswaCreate,
    MahasiswaUpdate,
    MahasiswaResponse
)

import crud


# ============================================================
# ROUTER MAHASISWA
# ============================================================

router = APIRouter(
    prefix="/mahasiswa",
    tags=["Mahasiswa"]
)


# ============================================================
# TAMBAH MAHASISWA
# ============================================================

@router.post(
    "",
    response_model=MahasiswaResponse,
    status_code=201
)
def create_mahasiswa(
    data: MahasiswaCreate,
    db: Session = Depends(get_db)
):

    # Cek NIM

    existing = (
        db.query(Mahasiswa)
        .filter(
            Mahasiswa.nim == data.nim
        )
        .first()
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="NIM sudah digunakan"
        )


    return crud.create_mahasiswa(
        db,
        data
    )


# ============================================================
# LIHAT SEMUA MAHASISWA
# ============================================================

@router.get(
    "",
    response_model=list[MahasiswaResponse]
)
def get_all_mahasiswa(
    db: Session = Depends(get_db)
):

    return crud.get_all_mahasiswa(
        db
    )


# ============================================================
# LIHAT DETAIL MAHASISWA
# ============================================================

@router.get(
    "/{mahasiswa_id}",
    response_model=MahasiswaResponse
)
def get_mahasiswa(
    mahasiswa_id: int,
    db: Session = Depends(get_db)
):

    mahasiswa = crud.get_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:

        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )


    return mahasiswa


# ============================================================
# UPDATE MAHASISWA
# ============================================================

@router.put(
    "/{mahasiswa_id}",
    response_model=MahasiswaResponse
)
def update_mahasiswa(
    mahasiswa_id: int,
    data: MahasiswaUpdate,
    db: Session = Depends(get_db)
):

    # Cek NIM baru

    if data.nim is not None:

        existing = (
            db.query(Mahasiswa)
            .filter(
                Mahasiswa.nim == data.nim,
                Mahasiswa.id != mahasiswa_id
            )
            .first()
        )

        if existing:

            raise HTTPException(
                status_code=400,
                detail="NIM sudah digunakan"
            )


    mahasiswa = crud.update_mahasiswa(
        db,
        mahasiswa_id,
        data
    )

    if not mahasiswa:

        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )


    return mahasiswa


# ============================================================
# HAPUS MAHASISWA
# ============================================================

@router.delete(
    "/{mahasiswa_id}"
)
def delete_mahasiswa(
    mahasiswa_id: int,
    db: Session = Depends(get_db)
):

    mahasiswa = crud.delete_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:

        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )


    return {
        "message": "Mahasiswa berhasil dihapus"
    }