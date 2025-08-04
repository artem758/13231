import requests

def test_hello():
    url = "http://localhost:8000/hello"
    response = requests.get(url)
    assert response.status_code == 200
    assert response.json()["message"] == "Привет от LV‑REX 🧠"
