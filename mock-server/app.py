from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

# Load customers from JSON file when the app starts
def load_customers():
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')
    with open(data_path, 'r') as f:
        return json.load(f)

CUSTOMERS = load_customers()

# ── Health Check ──────────────────────────────────────────────
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "mock-server"})

# ── Get all customers (paginated) ────────────────────────────
@app.route('/api/customers', methods=['GET'])
def get_customers():
    page  = int(request.args.get('page',  1))
    limit = int(request.args.get('limit', 10))

    start = (page - 1) * limit
    end   = start + limit
    paged = CUSTOMERS[start:end]

    return jsonify({
        "data":  paged,
        "total": len(CUSTOMERS),
        "page":  page,
        "limit": limit
    })

# ── Get single customer ───────────────────────────────────────
@app.route('/api/customers/<customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = next((c for c in CUSTOMERS if c['customer_id'] == customer_id), None)
    if not customer:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify(customer)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)