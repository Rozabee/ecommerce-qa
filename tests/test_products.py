import pytest


def test_get_all_products(session, base_url):

    response = session.get(f"{base_url}/products")
    assert response.status_code == 200

    products = response.json()
    assert isinstance(products, list)
    assert len(products) > 0

    first_product = products[0]
    expected_fields = ["id", "title", "price", "description", "category", "image"]
    for field in expected_fields:
        assert field in first_product, f"Missing field: {field}"

def test_get_single_product(session,base_url):
    
    response = session.get(f"{base_url}/products/1")
    assert response.status_code == 200

    product = response.json()
    assert product["id"] == 1
    assert isinstance(product["title"], str)
    assert isinstance(product["price"], (int, float))
    

def test_get_categories(session, base_url):
    
    response = session.get(f"{base_url}/products/categories")
    assert response.status_code == 200

    categories = response.json()
    assert isinstance(categories, list)
    assert len(categories) > 0
    for category in categories:
        assert isinstance(category, str)


@pytest.mark.parametrize("product_id", [1, 2, 5, 10, 20])
def test_get_product_by_id(session, base_url, product_id):
    
    response = session.get(f"{base_url}/products/{product_id}")
    assert response.status_code == 200

    product = response.json()
    assert product["id"] == product_id
    assert "title" in product
    assert "price" in product


@pytest.mark.parametrize("category", [
    "electronics",
    "jewelery",
    "men's clothing",
    "women's clothing",
])
def test_get_products_by_category(session, base_url, category):
    
    response = session.get(f"{base_url}/products/category/{category}")
    assert response.status_code == 200

    products = response.json()
    assert isinstance(products, list)
    assert len(products) > 0
    for product in products:
        assert product["category"] == category 