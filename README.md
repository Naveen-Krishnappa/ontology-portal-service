# Ontology Portal - Backend

## Technology Stack

- Python 3.14.1
- FastAPI
- Uvicorn
- PostgreSQL 15
- psycopg
- python-dotenv

## Prerequisites

Install:

- Python
- PostgreSQL
- pgAdmin 4 (optional)

Verify Python:

    python --version

Verify pip:

    python -m pip --version

## Project Setup

### 1. Navigate to the backend directory

    cd C:\Project\ontology-portal\ontology-backend

### 2. Install dependencies

    python -m pip install fastapi uvicorn psycopg python-dotenv

### 3. Configure PostgreSQL

Ensure PostgreSQL is installed and running.

Create a database named:

    ontology_db

The default PostgreSQL port is:

    5432

Use pgAdmin or psql to create and manage the database.

## Environment Configuration

Create a `.env` file in the backend root directory.

Example:

    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=ontology_db
    DB_USER=postgres
    DB_PASSWORD=YOUR_POSTGRES_PASSWORD

Replace the password with your actual PostgreSQL password.

Do not commit `.env` to source control.


## Start the Backend

Run:

    python -m uvicorn app.main:app --reload

The backend starts at:

    http://127.0.0.1:8000

## API Endpoints

### Health Check

    GET /health

Expected response:

    {
      "status": "UP"
    }

### Retrieve Ontology Items

    GET /api/parent-concepts

Returns  records from PostgreSQL.


## Swagger API Documentation

Open:

    http://127.0.0.1:8000/docs

Swagger UI allows APIs to be tested directly.

## Troubleshooting

### Backend does not start

Verify Python and dependencies:

    python --version
    python -m pip show fastapi uvicorn psycopg python-dotenv

### Database connection fails

Check:

1. PostgreSQL service is running.
2. Database name is correct.
3. Username and password are correct.
4. Port 5432 is available.
5. `.env` contains the correct connection settings.

### API returns 500 Internal Server Error

Check the FastAPI terminal logs.

Verify the `parent_concepts` table exists.

### Port 8000 is already in use

Stop the existing backend process before starting another instance.

## Security Notes

- Keep database passwords in `.env`.
- Do not commit credentials to Git.
- Do not expose the development server publicly.
- Use appropriate authentication and secret management
  before any production deployment.
