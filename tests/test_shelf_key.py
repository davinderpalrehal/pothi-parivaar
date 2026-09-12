import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine

from app.main import app
from app.database import get_session
from app.services.shelf_key import (
    CLASSIFICATION_CONFIRMED,
    CLASSIFICATION_PROVISIONAL,
    format_shelf_key,
    normalize_status,
    normalize_topic,
)

test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(test_engine)
    with Session(test_engine) as session:
        yield session
    SQLModel.metadata.drop_all(test_engine)


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_format_shelf_key_scheme_a():
    assert (
        format_shelf_key("BL2017", "kes", "eng", "Singh", 1998)
        == "BL2017.KES · eng · Singh · 1998"
    )


def test_format_shelf_key_legacy_cutter():
    assert format_shelf_key("PN", None, None, None, None, "S26") == "PN S26"


def test_normalize_topic_and_status():
    assert normalize_topic("  reh ") == "REH"
    assert normalize_topic("") is None
    assert normalize_status("Confirmed") == CLASSIFICATION_CONFIRMED
    with pytest.raises(ValueError):
        normalize_topic("kesh-too-long")
    with pytest.raises(ValueError):
        normalize_status("final")


def test_put_provisional_then_confirm(client: TestClient):
    created = client.post("/api/v1/books", json={"title": "Kesh booklet"}).json()
    book_id = created["id"]
    assert created["shelf_key"] is None
    assert created["classification_status"] is None

    provisional = client.put(
        f"/api/v1/books/{book_id}",
        json={
            "lcc_call_number": "BL2017",
            "cutter_number": "S26",
            "subject_topic": "",
            "language": "pan",
            "shelf_who": "Singh",
            "publication_year": 2001,
            "classification_status": CLASSIFICATION_PROVISIONAL,
        },
    )
    assert provisional.status_code == 200, provisional.text
    body = provisional.json()
    assert body["classification_status"] == CLASSIFICATION_PROVISIONAL
    assert body["shelf_key"] == "BL2017 · pan · Singh · 2001"
    assert body["subject_topic"] is None

    confirmed = client.put(
        f"/api/v1/books/{book_id}",
        json={
            "subject_topic": "KES",
            "classification_status": CLASSIFICATION_CONFIRMED,
        },
    )
    assert confirmed.status_code == 200, confirmed.text
    assert confirmed.json()["shelf_key"] == "BL2017.KES · pan · Singh · 2001"
    assert confirmed.json()["classification_status"] == CLASSIFICATION_CONFIRMED


def test_house_only_book_exposes_publisher_for_who(client: TestClient):
    created = client.post(
        "/api/v1/books",
        json={"title": "Tracts", "publisher_name": "Sikh Missionary College"},
    )
    assert created.status_code == 201, created.text
    body = created.json()
    assert body["authors"] == []
    assert body["publisher"]["name"] == "Sikh Missionary College"
    fetched = client.get(f"/api/v1/books/{body['id']}")
    assert fetched.json()["publisher"]["name"] == "Sikh Missionary College"
    assert fetched.json()["shelf_who"] is None


def test_reject_unknown_status(client: TestClient):
    created = client.post("/api/v1/books", json={"title": "X"}).json()
    res = client.put(
        f"/api/v1/books/{created['id']}",
        json={"classification_status": "done"},
    )
    assert res.status_code == 422
