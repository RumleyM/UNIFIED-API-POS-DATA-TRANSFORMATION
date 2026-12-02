def transform_items(items):
    transformed = []

    for item in items:
        transformed.append({
            "id": item["id"],
            "sku_id": "SPTBG-" + str(item["id"]),
            "sku_name": item["name"],
            "quantity": item["quantity_on_hand"],
            "unit_price": float(item["price"]),
            "currency": item["currency"],
            "transaction_date": item["created"],
            "source_type": "items",
            "status": "available"
        })

    return transformed


def transform_orders(orders):
    transformed = []

    for order in orders:
        transformed.append({
            "id": int(order["id"]),
            "sku_id": "SPTBG-" + str(order["sku_id"]),
            "sku_name": order["sku_name"],
            "quantity": int(order["quantity"]),
            "unit_price": float(order["unit_price"]),
            "total_price": float(order["total_price"]),
            "currency": order["currency"],
            "transaction_date": order["transaction_date"],
            "source_type": "orders",
            "status": order["status"]
        })

    return transformed
