import pytest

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
