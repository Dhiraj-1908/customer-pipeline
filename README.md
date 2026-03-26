# Customer Data Pipeline

A production style data pipeline built with 
**Flask**
**FastAPI** 
**PostgreSQL** — all orchestrated with **Docker Compose**.

## Architecture

┌─────────────────────┐        ┌──────────────────────┐        ┌─────────────────┐
│   Flask Mock Server │ ──────▶│  FastAPI Pipeline    │ ──────▶│   PostgreSQL    │
│     port: 5000      │  HTTP  │     port: 8000       │  SQL   │   port: 5432    │
│                     │        │                      │        │                 │
│  Serves customer    │        │  Fetches + ingests   │        │  Stores customer│
│  data from JSON file│        │  data into database  │        │  records        │
└─────────────────────┘        └──────────────────────┘        └─────────────────┘


## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop) (running)
- Git

## Quick Start

# Clone the repository
git clone https://github.com/YOUR_USERNAME/customer-pipeline.git
cd customer-pipeline

# Start all 3 services
docker-compose up --build


postgres          ✅  database system is ready to accept connections
mock-server       ✅  Running on http://0.0.0.0:5000
pipeline-service  ✅  Uvicorn running on http://0.0.0.0:8000


## API Endpoints

a. Flask Mock Server — `http://localhost:5000`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/customers?page=1&limit=10` | Paginated customer list |
| GET | `/api/customers/{id}` | Single customer |

b. FastAPI Pipeline Service — `http://localhost:8000`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/ingest` | Fetch all data from Flask → upsert into PostgreSQL |
| GET | `/api/customers?page=1&limit=10` | Paginated results from database |
| GET | `/api/customers/{id}` | Single customer from database |


## Test Outputs

### 1. Flask Health Check

$ curl http://localhost:5000/api/health

json
{
  "service": "mock-server",
  "status": "healthy"
}


### 2. Flask — Paginated Customer List

$ curl "http://localhost:5000/api/customers?page=1&limit=5"

json
{
  "data": [
    {
      "account_balance": 15234.5,
      "address": "12 MG Road, Bengaluru, Karnataka 560001",
      "created_at": "2023-01-10T10:00:00",
      "customer_id": "CUST001",
      "date_of_birth": "1990-05-15",
      "email": "aarav.sharma@example.com",
      "first_name": "Aarav",
      "last_name": "Sharma",
      "phone": "+91-9876543210"
    },
    {
      "account_balance": 8750.0,
      "address": "45 Nehru Street, Mumbai, Maharashtra 400001",
      "created_at": "2023-02-14T09:30:00",
      "customer_id": "CUST002",
      "date_of_birth": "1992-08-22",
      "email": "priya.patel@example.com",
      "first_name": "Priya",
      "last_name": "Patel",
      "phone": "+91-9123456789"
    },
    {
      "account_balance": 32100.75,
      "address": "7 Park Avenue, Delhi 110001",
      "created_at": "2023-01-20T14:00:00",
      "customer_id": "CUST003",
      "date_of_birth": "1988-03-11",
      "email": "rohan.mehta@example.com",
      "first_name": "Rohan",
      "last_name": "Mehta",
      "phone": "+91-9988776655"
    },
    {
      "account_balance": 5400.0,
      "address": "22 Jubilee Hills, Hyderabad, Telangana 500033",
      "created_at": "2023-03-05T11:15:00",
      "customer_id": "CUST004",
      "date_of_birth": "1995-11-30",
      "email": "sneha.reddy@example.com",
      "first_name": "Sneha",
      "last_name": "Reddy",
      "phone": "+91-9765432100"
    },
    {
      "account_balance": 21000.0,
      "address": "33 Civil Lines, Jaipur, Rajasthan 302006",
      "created_at": "2023-01-15T08:45:00",
      "customer_id": "CUST005",
      "date_of_birth": "1985-07-19",
      "email": "vikram.singh@example.com",
      "first_name": "Vikram",
      "last_name": "Singh",
      "phone": "+91-9654321098"
    }
  ],
  "limit": 5,
  "page": 1,
  "total": 22
}


### 3. Flask — Single Customer

$ curl http://localhost:5000/api/customers/CUST001

json
{
  "account_balance": 15234.5,
  "address": "12 MG Road, Bengaluru, Karnataka 560001",
  "created_at": "2023-01-10T10:00:00",
  "customer_id": "CUST001",
  "date_of_birth": "1990-05-15",
  "email": "aarav.sharma@example.com",
  "first_name": "Aarav",
  "last_name": "Sharma",
  "phone": "+91-9876543210"
}


### 4. FastAPI — Ingest Data (Flask → PostgreSQL)

$ curl -X POST http://localhost:8000/api/ingest
json
{
  "status": "success",
  "records_processed": 22
}


### 5. FastAPI — Query Customers from Database

$ curl "http://localhost:8000/api/customers?page=1&limit=5"
json
{
  "data": [
    {
      "account_balance": 15234.5,
      "address": "12 MG Road, Bengaluru, Karnataka 560001",
      "created_at": "2023-01-10T10:00:00",
      "customer_id": "CUST001",
      "date_of_birth": "1990-05-15",
      "email": "aarav.sharma@example.com",
      "first_name": "Aarav",
      "last_name": "Sharma",
      "phone": "+91-9876543210"
    }
  ],
  "limit": 5,
  "page": 1,
  "total": 22
}


### 6. FastAPI — Single Customer from Database

$ curl http://localhost:8000/api/customers/CUST001
json
{
  "account_balance": 15234.5,
  "address": "12 MG Road, Bengaluru, Karnataka 560001",
  "created_at": "2023-01-10T10:00:00",
  "customer_id": "CUST001",
  "date_of_birth": "1990-05-15",
  "email": "aarav.sharma@example.com",
  "first_name": "Aarav",
  "last_name": "Sharma",
  "phone": "+91-9876543210"
}


### 7. 404 — Customer Not Found

$ curl http://localhost:5000/api/customers/CUST999
json
{
  "error": "Customer not found"
}


## Tech Stack

| Layer | Technology |
|-------|-----------|
| Mock API | Flask 3.0 |
| Pipeline API | FastAPI + Uvicorn |
| Database | PostgreSQL 15 |
| ORM | SQLAlchemy 2.0 |
| Containerisation | Docker + Docker Compose |

## Stopping the Services
docker-compose down
