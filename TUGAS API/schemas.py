from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict
)


# ============================================================
# SCHEMA DOSEN
# ============================================================

class DosenCreate(BaseModel):

    nama: str
    username: str
    password: str


class DosenUpdate(BaseModel):

    nama: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None


class DosenResponse(BaseModel):

    id: int
    nama: str
    username: str

    model_config = ConfigDict(
        from_attributes=True
    )


# ============================================================
# SCHEMA MAHASISWA
# ============================================================

class MahasiswaCreate(BaseModel):

    nama: str
    nim: str


class MahasiswaUpdate(BaseModel):

    nama: Optional[str] = None
    nim: Optional[str] = None


class MahasiswaResponse(BaseModel):

    id: int
    nama: str
    nim: str

    model_config = ConfigDict(
        from_attributes=True
    )


# ============================================================
# SCHEMA TRAINING
# ============================================================

class TrainingCreate(BaseModel):

    nama_training: str
    deskripsi: Optional[str] = None
    dosen_id: int


class TrainingUpdate(BaseModel):

    nama_training: Optional[str] = None
    deskripsi: Optional[str] = None
    dosen_id: Optional[int] = None


class TrainingResponse(BaseModel):

    id: int
    nama_training: str
    deskripsi: Optional[str]
    dosen_id: int

    model_config = ConfigDict(
        from_attributes=True
    )


# ============================================================
# SCHEMA DETAIL TRAINING
# ============================================================

class TrainingDetailResponse(BaseModel):

    id: int
    nama_training: str
    deskripsi: Optional[str]
    dosen_id: int

    mahasiswa: list[MahasiswaResponse]

    model_config = ConfigDict(
        from_attributes=True
    )