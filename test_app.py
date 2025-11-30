import pytest
from app import app

def test_home():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200
    assert b"Bienvenue" in response.data

def test_predict():
    tester = app.test_client()
    response = tester.post('/predict', json={"revenu": 3000, "age": 28})
    assert response.status_code == 200
    assert b"risque" in response.data