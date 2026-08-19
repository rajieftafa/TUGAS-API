from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database import get_db

from models import Dosen

from schemas import (
    TrainingCreate,
    TrainingUpdate,
    TrainingResponse,
    TrainingDetailResponse
)

import crud


# ============================================================
# ROUTER TRAINING
# ============================================================

router = APIRouter(
    prefix="/training",
    tags=["Training"]
)


# ============================================================
# TAMBAH TRAINING
# ============================================================

@router.post(
    "",
    response_model=TrainingResponse,
    status_code=201
)
def create_training(
    data: TrainingCreate,
    db: Session = Depends(get_db)
):

    # Cek apakah dosen ada

    dosen = (
        db.query(Dosen)
        .filter(
            Dosen.id == data.dosen_id
        )
        .first()
    )

    if not dosen:

        raise HTTPException(
            status_code=404,
            detail="Dosen tidak ditemukan"
        )


    return crud.create_training(
        db,
        data
    )


# ============================================================
# LIHAT SEMUA TRAINING
# ============================================================

@router.get(
    "",
    response_model=list[TrainingResponse]
)
def get_all_training(
    db: Session = Depends(get_db)
):

    return crud.get_all_training(
        db
    )


# ============================================================
# LIHAT DETAIL TRAINING
# BESERTA PESERTA
# ============================================================

@router.get(
    "/{training_id}",
    response_model=TrainingDetailResponse
)
def get_training(
    training_id: int,
    db: Session = Depends(get_db)
):

    training = crud.get_training(
        db,
        training_id
    )

    if not training:

        raise HTTPException(
            status_code=404,
            detail="Training tidak ditemukan"
        )


    return training


# ============================================================
# UPDATE TRAINING
# ============================================================

@router.put(
    "/{training_id}",
    response_model=TrainingResponse
)
def update_training(
    training_id: int,
    data: TrainingUpdate,
    db: Session = Depends(get_db)
):

    # Jika dosen diubah,
    # cek apakah dosen baru ada

    if data.dosen_id is not None:

        dosen = (
            db.query(Dosen)
            .filter(
                Dosen.id == data.dosen_id
            )
            .first()
        )

        if not dosen:

            raise HTTPException(
                status_code=404,
                detail="Dosen tidak ditemukan"
            )


    training = crud.update_training(
        db,
        training_id,
        data
    )

    if not training:

        raise HTTPException(
            status_code=404,
            detail="Training tidak ditemukan"
        )


    return training


# ============================================================
# HAPUS TRAINING
# ============================================================

@router.delete(
    "/{training_id}"
)
def delete_training(
    training_id: int,
    db: Session = Depends(get_db)
):

    training = crud.delete_training(
        db,
        training_id
    )

    if not training:

        raise HTTPException(
            status_code=404,
            detail="Training tidak ditemukan"
        )


    return {
        "message": "Training berhasil dihapus"
    }


# ============================================================
# TAMBAH PESERTA TRAINING
# ============================================================

@router.post(
    "/{training_id}/peserta/{mahasiswa_id}"
)
def add_peserta(
    training_id: int,
    mahasiswa_id: int,
    db: Session = Depends(get_db)
):

    training, error = (
        crud.add_mahasiswa_to_training(
            db,
            training_id,
            mahasiswa_id
        )
    )


    if error:

        status_code = 400

        if error in [
            "Training tidak ditemukan",
            "Mahasiswa tidak ditemukan"
        ]:

            status_code = 404


        raise HTTPException(
            status_code=status_code,
            detail=error
        )


    return {
        "message": (
            "Mahasiswa berhasil "
            "ditambahkan ke training"
        ),
        "training_id": training_id,
        "mahasiswa_id": mahasiswa_id
    }


# ============================================================
# MENGELUARKAN PESERTA TRAINING
# ============================================================

@router.delete(
    "/{training_id}/peserta/{mahasiswa_id}"
)
def remove_peserta(
    training_id: int,
    mahasiswa_id: int,
    db: Session = Depends(get_db)
):

    training, error = (
        crud.remove_mahasiswa_from_training(
            db,
            training_id,
            mahasiswa_id
        )
    )


    if error:

        status_code = 400

        if error in [
            "Training tidak ditemukan",
            "Mahasiswa tidak ditemukan"
        ]:

            status_code = 404


        raise HTTPException(
            status_code=status_code,
            detail=error
        )


    return {
        "message": (
            "Mahasiswa berhasil "
            "dikeluarkan dari training"
        ),
        "training_id": training_id,
        "mahasiswa_id": mahasiswa_id
    }