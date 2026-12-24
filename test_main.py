from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# Test 1: Valid input
def test_valid_mobile():
    response = client.post(
    "/mobiles",
json={
"mobile_name": "Samsung",
"price": 25000.0,
"quantity": 5
}
)

    assert response.status_code == 200
    assert response.json()["message"] == "Mobile added successfully"


# Test 2: Missing input
def test_missing_mobile_name():
    response = client.post(
"/mobiles",
    json={
    "price": 25000.0,
    "quantity": 5
}
)

    assert response.status_code == 422


# Test 3: Wrong data type
def test_wrong_data_type():
    response = client.post(
     "/mobiles",
     json={
        "mobile_name": "Samsung",
        "price": "twenty thousand",
        "quantity": 5
    }
)

    assert response.status_code == 422


# Test 4: Zero price (boundary input)
def test_zero_price():
    response = client.post(
"/mobiles",
    json={
    "mobile_name": "Samsung",
    "price": 0.0,
    "quantity": 5
    }
)

    assert response.status_code == 400


# Test 5: Negative quantity
def test_negative_quantity():
    response = client.post(
"/mobiles",
json={
"mobile_name": "Samsung",
"price": 25000.0,
"quantity": -5
}
)

    assert response.status_code == 400


# Test 6: Empty mobile name
def test_empty_mobile_name():
    response = client.post(
"/mobiles",
json={
"mobile_name": " ",
"price": 25000.0,
"quantity": 5
}
)

    assert response.status_code == 400


# Test 7: Zero stock is allowed
def test_zero_quantity():
    response = client.post(
"/mobiles",
json={
"mobile_name": "Samsung",
"price": 25000.0,
"quantity": 0
}
)

    assert response.status_code == 200


# Test 8: Multiple contradictory business values
def test_multiple_business_rule_failures():
    response = client.post(
"/mobiles",
json={
"mobile_name": "Samsung",
"price": -100.0,
"quantity": -5
}
)

    assert response.status_code == 400
    assert len(response.json()["detail"]) == 2
