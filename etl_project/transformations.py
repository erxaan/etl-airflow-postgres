from __future__ import annotations

import pandas as pd


def build_dimensions_and_facts(
    customers: pd.DataFrame,
    products: pd.DataFrame,
    orders: pd.DataFrame,
    order_items: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Трансформация
    - dim_customers уникальные клиенты
    - dim_products уникальные товары
    - fact_orders сумма и количество по каждому заказу
    """
    dim_customers = customers.drop_duplicates(subset=["customer_id"]).copy()
    dim_products = products.drop_duplicates(subset=["product_id"]).copy()

    merged = (
        order_items.merge(orders, on="order_id", how="inner")
        .merge(products[["product_id", "price"]], on="product_id", how="inner")
    )

    merged["line_amount"] = merged["quantity"] * merged["price"]

    fact_orders = (
        merged.groupby(["order_id", "customer_id", "order_date"], as_index=False)
        .agg(total_amount=("line_amount", "sum"), total_items=("quantity", "sum"))
        .sort_values("order_id")
    )

    return dim_customers, dim_products, fact_orders

