from flask import Flask, jsonify
from models import Session, UnifiedRecord

app = Flask(__name__)

@app.route("/records")
def get_records():
    session = Session()
    try:
        records = session.query(UnifiedRecord).all()
        return jsonify([
            {
                c.name: getattr(record, c.name)
                for c in record.__table__.columns
            }
            for record in records
        ])
    finally:
        session.close()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5051)
