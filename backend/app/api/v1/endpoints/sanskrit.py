"""Endpoint Kamus Bahasa Sanskerta (Devanagari, IAST, & Serapan Jawa)."""

from fastapi import APIRouter, HTTPException, Query

from app.schemas.sanskrit import (
    SanskritCategoriesResponse,
    SanskritDetailResponse,
    SanskritSearchResponse,
)
from app.services.sanskrit import (
    get_sanskrit_categories,
    get_sanskrit_entry,
    search_sanskrit,
)

router = APIRouter()


@router.get("", response_model=SanskritSearchResponse)
@router.get("/", response_model=SanskritSearchResponse, include_in_schema=False)
def list_sanskrit(
    q: str | None = Query(
        None,
        max_length=100,
        description="Kata kunci pencarian (Devanagari, IAST, Latin, Indonesia, atau Jawa)",
    ),
    kategori: str | None = Query(None, max_length=60, description="Filter kategori"),
    kelas_kata: str | None = Query(None, max_length=60, description="Filter kelas kata"),
    page: int = Query(1, ge=1, description="Nomor halaman"),
    limit: int = Query(12, ge=1, le=100, description="Jumlah maksimal data"),
) -> dict:
    return search_sanskrit(
        q=q,
        kategori=kategori,
        kelas_kata=kelas_kata,
        page=page,
        limit=limit,
    )


@router.get("/categories", response_model=SanskritCategoriesResponse)
def list_sanskrit_categories() -> dict:
    return get_sanskrit_categories()


@router.get("/{entry_id}", response_model=SanskritDetailResponse)
def read_sanskrit_entry(entry_id: int) -> dict:
    entry = get_sanskrit_entry(entry_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="Entri Sanskerta tidak ditemukan.")
    return {"status": "success", "data": entry}
