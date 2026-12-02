import hashlib
import json
from datetime import datetime
from ingestion import fetch_items, fetch_orders_soap
from transformation import transform_items, transform_orders
from models import Session, UnifiedRecord

def run_etl():
    print("Starting ETL pipeline...")

    items = transform_items(fetch_items())
    orders = transform_orders(fetch_orders_soap())

    session = Session()

    try:
        for record in items + orders:
            data = record.copy()
            data.pop("id", None)
            data.setdefault("total_price", data["unit_price"])
            data["raw_payload_hash"] = hashlib.md5(
                json.dumps(record, sort_keys=True).encode()
            ).hexdigest()
            data["transaction_date"] = datetime.fromisoformat(
                data["transaction_date"]
            )
            existing = session.query(UnifiedRecord).filter_by(
                raw_payload_hash=data["raw_payload_hash"]
            ).first()

            if existing is None:
                session.add(UnifiedRecord(**data))

        session.commit()
        print("Items loaded:", len(items))
        print("Orders loaded:", len(orders))
        print("ETL pipeline completed successfully")

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()
