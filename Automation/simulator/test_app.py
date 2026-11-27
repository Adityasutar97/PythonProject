from concurrent.futures import ThreadPoolExecutor
import pytest
from app import app
 
 
@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client
 
 
# Test GET all equipment
def test_get_equipment(client):
    response = client.get("/api/equipments")
 
    assert response.status_code == 200
 
    data = response.get_json()
 
    assert isinstance(data, list)
    assert len(data) == 20
    assert data[0]["id"] == 101
    assert data[0]["name"] == "Flight Control Unit"
    assert data[0]["status"] == "Operational"
    assert data[0]["type"] == "FCU"
 
 
# Test GET specific equipment using multiple IDs
@pytest.mark.parametrize("equipment_id", [101, 102, 103])
def test_get_specific_id(client, equipment_id):
    response = client.get(f"/api/equipment/{equipment_id}")
 
    assert response.status_code == 200
 
    data = response.get_json()
 
    assert isinstance(data, dict)
    assert data["id"] == equipment_id
 
 
# Test GET equipment using multithreading
def test_get_equipment_multithreading():
 
    def get_equipment(equipment_id):
        with app.test_client() as test_client:
            response = test_client.get(f"/api/equipment/{equipment_id}")
            return response.status_code, response.get_json()
 
    equipment_ids = [101, 102, 103]
 
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(get_equipment, equipment_ids))
 
    for equipment_id, (status_code, data) in zip(equipment_ids, results):
        assert status_code == 200
        assert isinstance(data, dict)
        assert data["id"] == equipment_id
 
 
# Test equipment not found
def test_get_missing_equipment(client):
    response = client.get("/api/equipment/999")
 
    assert response.status_code == 404
    assert response.get_json() == {"error": "Item not found"}