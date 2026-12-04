import os

import pytest
from django.test import Client

@pytest.mark.parametrize("path", ["/", "/interne/apercu/"])
def test_pages_require_login(client, path):
    assert client.get(path).url.startswith("/connexion/?next=")

@pytest.mark.django_db
def test_sign_in_preview_and_logout(client, django_user_model):
    django_user_model.objects.create_user(username="reviewer", password="test-password")
    assert client.post("/connexion/", {"username": "reviewer", "password": "test-password"}).url == "/"
    assert client.get("/").status_code == 200
    assert "Soldé" in client.get("/interne/apercu/").content.decode()
    assert client.post("/deconnexion/").url == "/connexion/"
    assert client.get("/").status_code == 302



@pytest.mark.skipif(os.getenv("SCHOOL_DEV") != "1", reason="Local HTTPS configuration")
@pytest.mark.parametrize(("origin", "include_token", "status"), [
    ("https://localhost:8000", True, 200),
    ("https://localhost:8000", False, 403),
    ("https://other.example", True, 403),
])
def test_local_login_origin(origin, include_token, status):
    browser = Client(enforce_csrf_checks=True, HTTP_HOST="localhost:8000")
    browser.get("/connexion/")
    data = {"csrfmiddlewaretoken": browser.cookies["csrftoken"].value} if include_token else {}
    response = browser.post("/connexion/", data, HTTP_ORIGIN=origin)
    assert response.status_code == status
