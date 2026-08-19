from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    Table
)

from sqlalchemy.orm import relationship

from database import Base


# ============================================================
# TABEL PENGHUBUNG
# MAHASISWA <-> TRAINING
# ============================================================

mahasiswa_training = Table(
    "mahasiswa_training",

    Base.metadata,

    Column(
        "mahasiswa_id",
        Integer,
        ForeignKey(
            "mahasiswa.id",
            ondelete="CASCADE"
        ),
        primary_key=True
    ),

    Column(
        "training_id",
        Integer,
        ForeignKey(
            "training.id",
            ondelete="CASCADE"
        ),
        primary_key=True
    )
)


# ============================================================
# MODEL DOSEN
# ============================================================

class Dosen(Base):

    __tablename__ = "dosen"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nama = Column(
        String(100),
        nullable=False
    )

    username = Column(
        String(50),
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )


    # --------------------------------------------------------
    # RELASI DOSEN -> TRAINING
    # Satu dosen dapat memiliki banyak training
    # --------------------------------------------------------

    trainings = relationship(
        "Training",
        back_populates="dosen",
        cascade="all, delete-orphan"
    )


# ============================================================
# MODEL MAHASISWA
# ============================================================

class Mahasiswa(Base):

    __tablename__ = "mahasiswa"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nama = Column(
        String(100),
        nullable=False
    )

    nim = Column(
        String(30),
        unique=True,
        nullable=False
    )


    # --------------------------------------------------------
    # RELASI MANY-TO-MANY
    # Mahasiswa dapat mengikuti banyak training
    # --------------------------------------------------------

    trainings = relationship(
        "Training",
        secondary=mahasiswa_training,
        back_populates="mahasiswa"
    )


# ============================================================
# MODEL TRAINING
# ============================================================

class Training(Base):

    __tablename__ = "training"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    nama_training = Column(
        String(150),
        nullable=False
    )

    deskripsi = Column(
        Text,
        nullable=True
    )

    dosen_id = Column(
        Integer,
        ForeignKey(
            "dosen.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )


    # --------------------------------------------------------
    # RELASI TRAINING -> DOSEN
    # Satu training dimiliki satu dosen
    # --------------------------------------------------------

    dosen = relationship(
        "Dosen",
        back_populates="trainings"
    )


    # --------------------------------------------------------
    # RELASI MANY-TO-MANY
    # Training dapat memiliki banyak mahasiswa
    # --------------------------------------------------------

    mahasiswa = relationship(
        "Mahasiswa",
        secondary=mahasiswa_training,
        back_populates="trainings"
    )