from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database import get_db

from models import Dosen

from schemas import (
    DosenCreate,
    DosenUpdate,
    DosenResponse
)

import crud


# ============================================================
# ROUTER DOSEN
# ============================================================

router = APIRouter(
    prefix="/dosen",
    tags=["Dosen"]
)


# ============================================================
# TAMBAH DOSEN
# ============================================================

@router.post(
    "",
    response_model=DosenResponse,
    status_code=201
)
def create_dosen(
    data: DosenCreate,
    db: Session = Depends(get_db)
):

    # Cek username

    existing = (
        db.query(Dosen)
        .filter(
            Dosen.username == data.username
        )
        .first()
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Username sudah digunakan"
        )


    return crud.create_dosen(
        db,
        data
    )


# ============================================================
# LIHAT SEMUA DOSEN
# ============================================================

@router.get(
    "",
    response_model=list[DosenResponse]
)
def get_all_dosen(
    db: Session = Depends(get_db)
):

    return crud.get_all_dosen(
        db
    )


# ============================================================
# LIHAT DETAIL DOSEN
# ============================================================

@router.get(
    "/{dosen_id}",
    response_model=DosenResponse
)
def get_dosen(
    dosen_id: int,
    db: Session = Depends(get_db)
):

    dosen = crud.get_dosen(
        db,
        dosen_id
    )

    if not dosen:

        raise HTTPException(
            status_code=404,
            detail="Dosen tidak ditemukan"
        )


    return dosen


# ============================================================
# UPDATE DOSEN
# ============================================================

@router.put(
    "/{dosen_id}",
    response_model=DosenResponse
)
def update_dosen(
    dosen_id: int,
    data: DosenUpdate,
    db: Session = Depends(get_db)
):

    # Cek username baru

    if data.username is not None:

        existing = (
            db.query(Dosen)
            .filter(
                Dosen.username == data.username,
                Dosen.id != dosen_id
            )
            .first()
        )

        if existing:

            raise HTTPException(
                status_code=400,
                detail="Username sudah digunakan"
            )


    dosen = crud.update_dosen(
        db,
        dosen_id,
        data
    )

    if not dosen:

        raise HTTPException(
            status_code=404,
            detail="Dosen tidak ditemukan"
        )


    return dosen


# ============================================================
# HAPUS DOSEN
# ============================================================

@router.delete(
    "/{dosen_id}"
)
def delete_dosen(
    dosen_id: int,
    db: Session = Depends(get_db)
):

    dosen = crud.delete_dosen(
        db,
        dosen_id
    )

    if not dosen:

        raise HTTPException(
            status_code=404,
            detail="Dosen tidak ditemukan"
        )


    return {
        "message": "Dosen berhasil dihapus"
    }