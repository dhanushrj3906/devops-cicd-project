from app.app import app
def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to DevOps CI/CD Project!" in response.data
