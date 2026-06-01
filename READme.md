# Python RBAC API

A minimal FastAPI-based Role-Based Access Control (RBAC) example with user registration and login.

## Project structure

- `app/main.py` - FastAPI application setup and route registration
- `app/auth.py` - password hashing and JWT token creation
- `app/database.py` - SQLAlchemy database configuration and session manager
- `app/models.py` - SQLAlchemy models for users and products
- `app/schemas.py` - Pydantic request models
- `app/routes/users.py` - user registration and login endpoints

## Features

- Register a new user with hashed password storage
- Login with email/password
- JWT access token generation with user role embedded
- PostgreSQL database connection using SQLAlchemy

## Requirements

The project expects these Python packages:

- `fastapi`
- `uvicorn`
- `sqlalchemy`
- `bcrypt`
- `python-jose`
- `psycopg2-binary`

Install dependencies with pip:

```bash
pip install fastapi uvicorn sqlalchemy bcrypt python-jose psycopg2-binary
```

## Database setup

Update `app/database.py` if needed. The default connection string is:

```python
DATABASE_URL = "postgresql://postgres:123@localhost/python_rbac_db"
```

Create the PostgreSQL database before running the API:

```bash
createdb python_rbac_db
```

## Run the application

From the `python-rbac-api` directory:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open the docs at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

- `POST /register`
  - Request body: `email`, `password`
  - Registers a new user with role `user`
- `POST /login`
  - Request body: `email`, `password`
  - Returns `access_token` and `token_type`

## Notes

- The current implementation stores the JWT signing key directly in `app/auth.py`. For production, move secrets into environment variables or a secrets manager.
- Role-based enforcement is prepared by including the `role` claim in the token, but route-level RBAC checks are not yet implemented.
