import json
from ..app import app

def test_hello_world():
    tester = app.test_client()
    response = tester.get("/")
    
    assert response.status_code == 200
    data = json.loads(response.data.decode("utf-8"))
    assert data["message"] == "Hello, World!"

