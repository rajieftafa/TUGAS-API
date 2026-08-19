from sqlalchemy.orm import Session

from models import (
    Dosen,
    Mahasiswa,
    Training
)


# ============================================================
# CRUD DOSEN
# ============================================================

def create_dosen(
    db: Session,
    data
):

    dosen = Dosen(
        nama=data.nama,
        username=data.username,
        password=data.password
    )

    db.add(dosen)

    db.commit()

    db.refresh(dosen)

    return dosen


def get_all_dosen(
    db: Session
):

    return db.query(Dosen).all()


def get_dosen(
    db: Session,
    dosen_id: int
):

    return (
        db.query(Dosen)
        .filter(Dosen.id == dosen_id)
        .first()
    )


def update_dosen(
    db: Session,
    dosen_id: int,
    data
):

    dosen = get_dosen(
        db,
        dosen_id
    )

    if not dosen:
        return None


    if data.nama is not None:

        dosen.nama = data.nama


    if data.username is not None:

        dosen.username = data.username


    if data.password is not None:

        dosen.password = data.password


    db.commit()

    db.refresh(dosen)

    return dosen


def delete_dosen(
    db: Session,
    dosen_id: int
):

    dosen = get_dosen(
        db,
        dosen_id
    )

    if not dosen:
        return None


    db.delete(dosen)

    db.commit()

    return dosen


# ============================================================
# CRUD MAHASISWA
# ============================================================

def create_mahasiswa(
    db: Session,
    data
):

    mahasiswa = Mahasiswa(
        nama=data.nama,
        nim=data.nim
    )

    db.add(mahasiswa)

    db.commit()

    db.refresh(mahasiswa)

    return mahasiswa


def get_all_mahasiswa(
    db: Session
):

    return db.query(Mahasiswa).all()


def get_mahasiswa(
    db: Session,
    mahasiswa_id: int
):

    return (
        db.query(Mahasiswa)
        .filter(
            Mahasiswa.id == mahasiswa_id
        )
        .first()
    )


def update_mahasiswa(
    db: Session,
    mahasiswa_id: int,
    data
):

    mahasiswa = get_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:
        return None


    if data.nama is not None:

        mahasiswa.nama = data.nama


    if data.nim is not None:

        mahasiswa.nim = data.nim


    db.commit()

    db.refresh(mahasiswa)

    return mahasiswa


def delete_mahasiswa(
    db: Session,
    mahasiswa_id: int
):

    mahasiswa = get_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:
        return None


    db.delete(mahasiswa)

    db.commit()

    return mahasiswa


# ============================================================
# CRUD TRAINING
# ============================================================

def create_training(
    db: Session,
    data
):

    training = Training(
        nama_training=data.nama_training,
        deskripsi=data.deskripsi,
        dosen_id=data.dosen_id
    )

    db.add(training)

    db.commit()

    db.refresh(training)

    return training


def get_all_training(
    db: Session
):

    return db.query(Training).all()


def get_training(
    db: Session,
    training_id: int
):

    return (
        db.query(Training)
        .filter(
            Training.id == training_id
        )
        .first()
    )


def update_training(
    db: Session,
    training_id: int,
    data
):

    training = get_training(
        db,
        training_id
    )

    if not training:
        return None


    if data.nama_training is not None:

        training.nama_training = (
            data.nama_training
        )


    if data.deskripsi is not None:

        training.deskripsi = (
            data.deskripsi
        )


    if data.dosen_id is not None:

        training.dosen_id = (
            data.dosen_id
        )


    db.commit()

    db.refresh(training)

    return training


def delete_training(
    db: Session,
    training_id: int
):

    training = get_training(
        db,
        training_id
    )

    if not training:
        return None


    db.delete(training)

    db.commit()

    return training


# ============================================================
# MENAMBAHKAN MAHASISWA KE TRAINING
# ============================================================

def add_mahasiswa_to_training(
    db: Session,
    training_id: int,
    mahasiswa_id: int
):

    training = get_training(
        db,
        training_id
    )

    if not training:

        return (
            None,
            "Training tidak ditemukan"
        )


    mahasiswa = get_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:

        return (
            None,
            "Mahasiswa tidak ditemukan"
        )


    # Cek apakah sudah mengikuti training

    if mahasiswa in training.mahasiswa:

        return (
            None,
            "Mahasiswa sudah mengikuti training"
        )


    training.mahasiswa.append(
        mahasiswa
    )

    db.commit()

    db.refresh(training)

    return (
        training,
        None
    )


# ============================================================
# MENGELUARKAN MAHASISWA DARI TRAINING
# ============================================================

def remove_mahasiswa_from_training(
    db: Session,
    training_id: int,
    mahasiswa_id: int
):

    training = get_training(
        db,
        training_id
    )

    if not training:

        return (
            None,
            "Training tidak ditemukan"
        )


    mahasiswa = get_mahasiswa(
        db,
        mahasiswa_id
    )

    if not mahasiswa:

        return (
            None,
            "Mahasiswa tidak ditemukan"
        )


    if mahasiswa not in training.mahasiswa:

        return (
            None,
            "Mahasiswa tidak mengikuti training ini"
        )


    training.mahasiswa.remove(
        mahasiswa
    )

    db.commit()

    db.refresh(training)

    return (
        training,
        None
    )