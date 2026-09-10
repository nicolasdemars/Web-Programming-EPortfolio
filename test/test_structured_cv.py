import json
import sys
import unittest
from pathlib import Path
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(0, str(Path(__file__).parent))

from database import Base, get_db  # noqa: E402
from main import app  # noqa: E402


def make_client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)

    def test_db():
        db = session_factory()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = test_db
    return TestClient(app)


def valid_draft():
    return {
        "nom": "Martin",
        "prenom": "Alex",
        "email": "alex@example.test",
        "telephone": "+33123456789",
        "titre": "Developpeur web",
        "resume": ["Construire des produits utiles."],
        "experiences": {
            "schema_version": 2,
            "entries": [{
                "id": str(uuid4()),
                "kind": "structured",
                "role": "Developpeur web",
                "organization": "Acme",
                "location": "Paris",
                "start": {"year": 2022, "month": 3},
                "end": None,
                "highlights": ["Lancement de la plateforme."],
            }],
        },
        "formations": [],
        "competences": ["Python"],
        "langues": ["Francais"],
    }


def authenticate(client):
    response = client.post(
        "/register",
        data={"email": "alex@example.test", "password": "secret-password"},
    )
    assert response.status_code == 200


class StructuredCVTests(unittest.TestCase):
    def test_preview_is_authenticated_and_does_not_persist(self):
        client = make_client()
        self.assertEqual(client.post("/preview-cv", json=valid_draft()).status_code, 401)
        authenticate(client)

        response = client.post("/preview-cv", json=valid_draft())

        self.assertEqual(response.status_code, 200)
        self.assertIn("Developpeur web", response.text)
        self.assertIn("non enregistre", response.text)
        self.assertEqual(client.get("/").status_code, 200)
        self.assertIn("Le CV genere apparaitra ici", client.get("/").text)

    def test_save_reload_and_export_use_the_saved_structured_experience(self):
        client = make_client()
        authenticate(client)
        draft = valid_draft()

        save_response = client.post("/save-cv", json=draft)
        reload_response = client.get("/")
        export_response = client.get("/export-cv")

        self.assertEqual(save_response.status_code, 200)
        self.assertEqual(reload_response.status_code, 200)
        self.assertEqual(export_response.status_code, 200)
        self.assertIn("Acme", reload_response.text)
        self.assertIn("Lancement de la plateforme.", export_response.text)

    def test_invalid_contract_is_rejected_without_changing_saved_cv(self):
        client = make_client()
        authenticate(client)
        draft = valid_draft()
        self.assertEqual(client.post("/save-cv", json=draft).status_code, 200)

        invalid = json.loads(json.dumps(draft))
        invalid["experiences"]["entries"][0]["id"] = "00000000-0000-0000-0000-000000000000"
        invalid["unexpected"] = True
        response = client.post("/save-cv", json=invalid)

        self.assertEqual(response.status_code, 422)
        self.assertIn("Acme", client.get("/export-cv").text)
