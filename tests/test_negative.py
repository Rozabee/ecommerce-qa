import pytest
from jsonschema import validate, ValidationError

PRODUCT_SCHEMA = {
    "type": "object",
    "required": ["id", "title", "price", "description", "category", "image"],
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "price": {"type": "number"},
        "description": {"type": "string"},
        "category": {"type": "string"},
        "image": {"type": "string"},
    },
}

def test_get_nonexistent_product(session, base_url):
    response = session.get(f"{base_url}/products/99999")
    assert response.status_code == 200

    # If response.text is empty, set product to None. Otherwise, parse the JSON.
    product = response.json() if response.text else None
    assert product is None, "Expected null/empty for nonexistent product ID"


def test_create_product_missing_fields(session, base_url):
    response = session.post(f"{base_url}/products", json={})
    data = response.json()
    assert "id" in data


def test_invalid_category(session, base_url):
    response = session.get(f"{base_url}/products/category/nonexistent")
    assert response.status_code == 200

    products = response.json()
    assert isinstance(products, list)
    assert len(products) == 0


def test_product_matches_schema(session, base_url):
    response = session.get(f"{base_url}/products/1")
    assert response.status_code == 200

    product = response.json()
    validate(instance=product, schema=PRODUCT_SCHEMA)

def test_all_products_match_schema(session, base_url):
    response = session.get(f"{base_url}/products")
    assert response.status_code == 200

    products = response.json()
    for product in products:
        validate(instance=product, schema=PRODUCT_SCHEMA)