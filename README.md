# Customer Data Pipeline

A 3-service Docker pipeline: Flask Mock Server → FastAPI Ingestion → PostgreSQL.

## Quick Start

```bash
# 1. Start all services
docker-compose up --build

# 2. Test Flask mock server
curl "http://localhost:5000/api/health"
curl "http://localhost:5000/api/customers?page=1&limit=5"
curl "http://localhost:5000/api/customers/CUST001"

# 3. Trigger data ingestion (Flask → PostgreSQL)
curl -X POST http://localhost:8000/api/ingest

# 4. Query ingested data
curl "http://localhost:8000/api/customers?page=1&limit=5"
curl "http://localhost:8000/api/customers/CUST001"

# 5. Stop all services
docker-compose down
```

## Architecture

```
Flask (port 5000)  ──►  FastAPI (port 8000)  ──►  PostgreSQL (port 5432)
  Mock Server            Pipeline Service           customer_db
```

## Services

| Service          | Port | Description                        |
|------------------|------|------------------------------------|
| mock-server      | 5000 | Serves customer JSON data          |
| pipeline-service | 8000 | Ingests data and queries from DB   |
| postgres         | 5432 | Stores customer records            |