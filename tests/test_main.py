from fastapi.testclient import TestClient
from app.main import app
# So essentially in a crux we are using this test_main file to test our endpoints that we created in the main file where we defined /documents etc along with any functions that they may perform within a json using return . Here we are using lines response which will get a response on this set api /documents/abc and we pass what we want in assert like status codes so for exmaple we can have a valid /documents/123 which would assert us a response ==200 which would pass cause the value is stored as an integer in the main . at the same time assert lets us test responses on the said jsons as well so we did on 21 line .
client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_document_id_must_be_a_number():
    response = client.get("/documents/abc")
    assert response.status_code == 422
   


def test_create_document():
    response = client.post("/documents", json={"title": "Book name Flaming lasso" , "content": "Hello"})    
    assert response.status_code == 200
    assert response.json() == {"title": "Book name Flaming lasso", "characters": 5}

def test_get_document():
    response = client.get("/documents/123")
    assert response.status_code == 200