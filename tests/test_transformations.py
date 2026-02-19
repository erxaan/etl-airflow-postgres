import pandas as pd

from etl_project.transformations import build_dimensions_and_facts


def test_build_dimensions_and_facts_basic():
    customers = pd.DataFrame(
        [
            {"customer_id": 1, "customer_name": "Alice", "country": "USA"},
        ]
    )
    products = pd.DataFrame(
        [
            {"product_id": 1, "product_name": "Laptop", "category": "Electronics", "price": 1000.0},
        ]
    )
    orders = pd.DataFrame(
        [
            {"order_id": 10, "customer_id": 1, "order_date": "2024-01-01"},
        ]
    )
    order_items = pd.DataFrame(
        [
            {"order_item_id": 100, "order_id": 10, "product_id": 1, "quantity": 2},
        ]
    )

    dim_customers, dim_products, fact_orders = build_dimensions_and_facts(
        customers, products, orders, order_items
    )

    assert len(dim_customers) == 1
    assert len(dim_products) == 1
    assert len(fact_orders) == 1

    row = fact_orders.iloc[0]
    assert row["order_id"] == 10
    assert row["total_items"] == 2
    assert row["total_amount"] == 2000.0

