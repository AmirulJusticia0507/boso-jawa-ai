"""Skema endpoint Kamus Bahasa Sanskerta."""

from pydantic import BaseModel


class SanskritItem(BaseModel):
    id: int
    devanagari: str
    iast: str
    latin: str
    arti_indonesia: str
    serapan_jawa: str
    kategori: str
    kelas_kata: str
    akar_kata: str
    contoh_kalimat: str


class SanskritSearchResponse(BaseModel):
    status: str = "success"
    total: int
    page: int
    limit: int
    has_next: bool
    data: list[SanskritItem]


class SanskritCategoryItem(BaseModel):
    name: str
    count: int


class SanskritCategoriesResponse(BaseModel):
    status: str = "success"
    total_entries: int
    categories: list[SanskritCategoryItem]
    word_classes: list[str]


class SanskritDetailResponse(BaseModel):
    status: str = "success"
    data: SanskritItem
