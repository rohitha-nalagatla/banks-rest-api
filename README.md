Bank API
========

This project implements a simple REST API that serves Indian bank and branch data through a simple and efficient REST API. The API allows consumers to fetch a list of banks, view branches for a specific bank, and retrieve detailed information for a single branch.

---
## Live URL

Base URL:
https://banks-rest-api.onrender.com/

Accessing the base URL (`/`) returns the API status and a list of available endpoints.

## Available Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| GET | `/` | API status and available endpoints |
| GET | `/api/banks` | Retrieve list of all banks |
| GET | `/api/branches?bank_id=<id>` | Retrieve branches for a specific bank |
| GET | `/api/branch?ifsc=<ifsc>` | Retrieve branch details by IFSC code |

---

## Methodology
-----------

The application is built using Flask and SQLAlchemy. The dataset was provided in CSV format and is loaded into a SQLite database using a one-time data ingestion script. Database tables are created explicitly, and data loading is handled separately to keep schema initialization and data insertion clean and transparent.

The REST API layer queries the database efficiently, using eager loading where required to avoid unnecessary database calls.

---

## Run Locally
-----------

1. Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

2. Initialize the database and load CSV data:

```bash
python scripts/init_db.py
python scripts/load_data.py
```

3. Run the application:

```bash
python run.py
```

---

## Tests

Run tests using:

```bash
pytest -q
```

---

## Time Taken

Approximately **6–8 hours**, including project setup, data ingestion, API implementation, testing, deployment and documentation.

---

## Notes

* Implemented as a REST API (GraphQL was not used).
* Eager loading (`joinedload`) is used to avoid N+1 query issues.
* SQLite was chosen for its simplicity and ease of setup.

```
