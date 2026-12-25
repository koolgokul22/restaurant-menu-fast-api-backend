from fastapi.testclient import TestClient

from data import menu
from main import app

client = TestClient(app)


def test_root_says_ok():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "OK"


def test_menu_returns_every_item():
    body = client.get("/menu").json()
    assert body["status"] == "success"
    assert body["count"] == len(menu)
    assert len(body["data"]) == len(menu)


def test_menu_filters_by_category():
    body = client.get("/menu", params={"category": "Dosa"}).json()
    assert body["count"] > 0
    assert all(item["category"] == "Dosa" for item in body["data"])


def test_category_filter_ignores_case():
    lower = client.get("/menu", params={"category": "dosa"}).json()
    upper = client.get("/menu", params={"category": "DOSA"}).json()
    assert lower["count"] == upper["count"] > 0


def test_unknown_category_is_not_found():
    response = client.get("/menu", params={"category": "Pizza"})
    assert response.status_code == 404
    assert "Pizza" in response.json()["detail"]


def test_get_item_by_id():
    response = client.get("/menu/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Masala Dosa"


def test_unknown_item_id_is_not_found():
    response = client.get(f"/menu/{len(menu) + 1000}")
    assert response.status_code == 404


def test_non_numeric_item_id_is_rejected():
    response = client.get("/menu/abc")
    assert response.status_code == 422


def test_openapi_contact_points_to_the_author():
    contact = client.get("/openapi.json").json()["info"]["contact"]
    assert contact == {"name": "koolgokul22", "url": "https://github.com/koolgokul22"}
