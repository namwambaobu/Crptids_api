# Cryptids API

A RESTful API built with **FastAPI**, **SQLAlchemy**, and **SQLite** for managing cryptid creatures and explorers.

The project uses a layered architecture to separate database operations, data validation, business logic, and HTTP routing.

## Tech Stack

- **Python** – Programming language
- **FastAPI** – API framework
- **SQLAlchemy** – ORM for database operations
- **SQLite** – Relational database
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server

## Project Structure

```text
Cryptids_api/
│
├── main.py
├── cryptids.db
│
└── src/
    ├── __init__.py
    │
    ├── database/
    │   ├── __init__.py
    │   ├── connection.py
    │   ├── init_db.py
    │   └── seed.py
    │
    ├── model/
    │   ├── __init__.py
    │   ├── creature.py
    │   └── explorer.py
    │
    ├── schema/
    │   ├── __init__.py
    │   ├── creature.py
    │   └── explorer.py
    │
    ├── services/
    │   ├── __init__.py
    │   ├── creature.py
    │   └── explorer.py
    │
    └── web/
        ├── __init__.py
        ├── creature.py
        └── explorer.py
```

## 1. Project Setup

Clone the repository:

```bash
git clone <repository-url>
cd Cryptids_api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy
```

## 2. Database Configuration

The application uses SQLite as its relational database and SQLAlchemy as its ORM.

The database connection is configured in:

`src/database/connection.py`

This file is responsible for:

- Creating the SQLite engine.
- Configuring database sessions.
- Defining the SQLAlchemy declarative base.
- Providing a database dependency using `get_db()`.

The database file is named `cryptids.db` and is stored in the project root directory.

## 3. Database Models

SQLAlchemy models define the database tables.

Located in `src/model/`.

### Creature Model

The `Creature` model represents cryptid records.

Fields:

- `id`
- `name`
- `country`
- `area`
- `description`
- `aka`

### Explorer Model

The `Explorer` model represents explorer records.

Fields:

- `id`
- `name`
- `country`
- `description`

## 4. Pydantic Schemas

Located in `src/schema/`.

Schemas handle request validation and response serialization.

Each resource has three schemas:

- `Base` – Defines shared fields.
- `Create` – Defines the data required when creating records.
- `Response` – Defines the data returned by the API, including the database ID.

Response schemas use:

```python
model_config = ConfigDict(from_attributes=True)
```

This allows Pydantic to serialize SQLAlchemy model instances.

## 5. Service Layer

Located in `src/services/`.

The service layer contains database operations and separates business logic from API routing.

Both Creature and Explorer services implement:

- Get all records.
- Get a record by ID.
- Create a record.
- Delete a record.

Services use SQLAlchemy sessions to interact with SQLite.

## 6. API Routers

Located in `src/web/`.

Routers expose service functionality through HTTP endpoints.

Each router handles its respective resource:

- `creature.py`
- `explorer.py`

Database sessions are injected using FastAPI's `Depends(get_db)`.

## 7. Database Initialization

Database tables are created using SQLAlchemy metadata.

The initialization script is located at:

`src/database/init_db.py`

Run:

```bash
python -m src.database.init_db
```

This creates the database tables if they do not already exist.

## 8. Seed the Database

The project includes a seed script containing sample data.

Located at:

`src/database/seed.py`

The seed script inserts:

- 5 cryptid creatures.
- 5 explorers.

Run:

```bash
python -m src.database.seed
```

The script checks whether each table already contains records before inserting sample data, preventing repeated seeding.

## 9. Run the Application

Start the development server:

```bash
fastapi dev main.py
```

Alternatively:

```bash
uvicorn main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

## 10. API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## 11. Available Endpoints

### Creatures

| Method | Endpoint                   | Description               |
| ------ | -------------------------- | ------------------------- |
| GET    | `/creatures/`              | Retrieve all creatures    |
| GET    | `/creatures/{creature_id}` | Retrieve a creature by ID |
| POST   | `/creatures/`              | Create a new creature     |
| DELETE | `/creatures/{creature_id}` | Delete a creature         |

### Explorers

| Method | Endpoint                   | Description                |
| ------ | -------------------------- | -------------------------- |
| GET    | `/explorers/`              | Retrieve all explorers     |
| GET    | `/explorers/{explorer_id}` | Retrieve an explorer by ID |
| POST   | `/explorers/`              | Create a new explorer      |
| DELETE | `/explorers/{explorer_id}` | Delete an explorer         |

## 12. Architecture Overview

The application follows a layered architecture:

```text
             Client
                |
                v
          FastAPI Routers
                |
                v
             Schemas
                |
                v
             Services
                |
                v
          SQLAlchemy Models
                |
                v
             SQLite
```

| Layer    | Responsibility                                    |
| -------- | ------------------------------------------------- |
| Web      | Handles HTTP requests and responses               |
| Schema   | Validates and serializes data                     |
| Services | Handles database operations                       |
| Model    | Defines database tables                           |
| Database | Manages connections and sessions                  |
| Main     | Initializes the application and registers routers |

## 13. Future Improvements

- Implement PUT and PATCH endpoints.
- Add relationships between creatures and explorers.
- Add pagination and filtering.
- Implement automated tests with Pytest.
- Add Alembic for database migrations.
- Introduce authentication and authorization.
- Add environment-based configuration.

---

**Cryptids API** – Exploring the mysterious world of cryptids through a RESTful API.
