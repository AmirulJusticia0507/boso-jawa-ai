from fastapi.testclient import TestClient

from app.main import app
from app.services.knowledge import static_sources
from app.services.sanskrit import SANSKRIT_CORPUS, normalize_sanskrit_text

client = TestClient(app)


def test_normalize_sanskrit_text_strips_diacritics() -> None:
    assert normalize_sanskrit_text("Śānti") == "santi"
    assert normalize_sanskrit_text("Jñāna") == "jnana"
    assert normalize_sanskrit_text("Mokṣa") == "moksa"
    assert normalize_sanskrit_text("Ātmā") == "atma"


def test_sanskrit_list_endpoint_returns_paginated_entries() -> None:
    response = client.get("/api/v1/sanskerta", params={"page": 1, "limit": 10})
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    assert body["total"] == len(SANSKRIT_CORPUS)
    assert body["total"] >= 100
    assert len(body["data"]) == 10
    assert body["has_next"] is True


def test_sanskrit_search_diacritic_insensitive_and_devanagari() -> None:
    resp_ascii = client.get("/api/v1/sanskerta", params={"q": "santi"})
    assert resp_ascii.status_code == 200
    data_ascii = resp_ascii.json()["data"]
    assert len(data_ascii) >= 1
    assert data_ascii[0]["iast"] == "śānti"

    resp_dev = client.get("/api/v1/sanskerta", params={"q": "धर्म"})
    assert resp_dev.status_code == 200
    data_dev = resp_dev.json()["data"]
    assert len(data_dev) >= 1
    assert data_dev[0]["latin"] == "dharma"


def test_sanskrit_filter_by_kategori_and_kelas_kata() -> None:
    response = client.get(
        "/api/v1/sanskerta",
        params={"kategori": "Angka & Waktu", "kelas_kata": "Numeralia (Saṃkhyā)"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["total"] >= 10
    for item in body["data"]:
        assert item["kategori"] == "Angka & Waktu"
        assert item["kelas_kata"] == "Numeralia (Saṃkhyā)"


def test_sanskrit_categories_endpoint() -> None:
    response = client.get("/api/v1/sanskerta/categories")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    assert body["total_entries"] == len(SANSKRIT_CORPUS)
    assert len(body["categories"]) == 8
    assert sum(c["count"] for c in body["categories"]) == len(SANSKRIT_CORPUS)


def test_sanskrit_detail_endpoint_and_404() -> None:
    ok_resp = client.get("/api/v1/sanskerta/1")
    assert ok_resp.status_code == 200
    assert ok_resp.json()["data"]["id"] == 1

    not_found = client.get("/api/v1/sanskerta/999999")
    assert not_found.status_code == 404


def test_sanskrit_is_integrated_into_knowledge_sources() -> None:
    sources = static_sources()
    sanskrit_sources = [s for s in sources if s["category"] == "sanskerta"]
    assert len(sanskrit_sources) == len(SANSKRIT_CORPUS)
