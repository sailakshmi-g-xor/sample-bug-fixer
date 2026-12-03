from app import get_customer


def test_get_customer_returns_an_existing_user():
    customer = get_customer()

    assert customer == {"id": 1, "name": "Alice"}
