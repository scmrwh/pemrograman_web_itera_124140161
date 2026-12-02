import pytest

def test_create_category(testapp):
    """Test Endpoint 1: POST /api/v1/categories."""
    payload = {
        "name": "Elektronik",
        "description": "Barang Elektronik"
    }
    # Nembak endpoint POST
    res = testapp.post_json('/api/v1/categories', payload, status=201)
    
    # Cek responnya bener
    assert res.json['name'] == "Elektronik"
    assert res.json['id'] is not None

def test_get_products(testapp):
    """Test Endpoint 2: GET /api/v1/products."""
    # Nembak endpoint GET (nggak perlu nulis ke database, jadi anti-lock)
    res = testapp.get('/api/v1/products', status=200)
    
    # Cek responnya berupa list
    assert isinstance(res.json, list)