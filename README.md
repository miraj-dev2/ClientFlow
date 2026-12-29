<<<<<<< HEAD
# ClientFlow API

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="65" alt="Python Logo"/>
  &nbsp;&nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" width="65" alt="FastAPI Logo"/>
</p>

<p align="center">
  <strong>A RESTful Client Management API built with Python and FastAPI</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Pydantic-v2-E92063?logo=pydantic" alt="Pydantic"/>
  <img src="https://img.shields.io/badge/API-REST-blue" alt="REST API"/>
  <img src="https://img.shields.io/badge/Status-In_Development-orange" alt="Status"/>
</p>

## Overview

ClientFlow API is a lightweight RESTful backend application designed to manage client information through a structured and validated API interface.

Built with Python and FastAPI, this project demonstrates the implementation of core CRUD operations, request and response validation using Pydantic, HTTP error handling, and REST API endpoint design.

The current implementation uses in-memory storage to handle client records, making it a practical foundation for learning backend development and preparing for future database integration.

## Features

- Create new client records
- Retrieve all clients
- Retrieve individual clients by ID
- Update existing clients using partial updates (PATCH)
- Delete client records
- Validate request data using Pydantic schemas
- Validate email addresses using `EmailStr`
- Manage client status using Python Enums
- Prevent duplicate email addresses and phone numbers
- Handle missing clients with HTTP 404 errors
- Handle duplicate client information with HTTP 409 errors
- Generate client IDs and registration dates
- Use FastAPI response models for structured API responses
- Automatically generate interactive API documentation

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Core programming language |
| FastAPI | API framework |
| Pydantic v2 | Data validation and serialization |
| Uvicorn | ASGI server |
| Swagger UI | Interactive API documentation |

## Project Structure

```text
ClientFlow/
│
├── app/
│   ├── main.py
│   ├── models.py
│   └── api/
│       └── routes/
│           └── clients.py
│
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd ClientFlow
```

### 2. Create a Virtual Environment

```bash
uv venv
```

### 3. Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Run the Application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

- **Base URL:** http://127.0.0.1:8000
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/clients/` | Create a new client |
| GET | `/clients/` | Retrieve all clients |
| GET | `/clients/{client_id}` | Retrieve a client by ID |
| PATCH | `/clients/{client_id}` | Partially update a client |
| DELETE | `/clients/{client_id}` | Delete a client |

## Client Data Model

Client records contain the following information:

| Field | Description |
|---|---|
| `id` | Unique client identifier |
| `name` | Client's full name |
| `company` | Company name |
| `email` | Client's email address |
| `phone` | Contact number |
| `service` | Requested service |
| `status` | Client status: active, inactive, or lead |
| `date_joined` | Client registration date |

## Example Request

### Create a Client

**POST** `/clients/`

```json
{
  "name": "Miraj Khan",
  "company": "ClientFlow Solutions",
  "email": "miraj@example.com",
  "phone": "+8801712345678",
  "service": "Backend API Development",
  "status": "active"
}
```

### Partially Update a Client

**PATCH** `/clients/1`

```json
{
  "name": "Miraj Khan"
}
```

Only the provided fields are updated. Other client information remains unchanged.

## Learning Objectives

This project is part of my backend development journey, focusing on:

- RESTful API design
- FastAPI routing and request handling
- Pydantic validation and response schemas
- CRUD operation implementation
- HTTP status codes and exception handling
- Data integrity and duplicate checking
- Backend application structure

## Current Limitations

- Client records are stored in memory and reset when the application restarts.
- Authentication and authorization are not implemented yet.
- Persistent database storage is not yet integrated.
- Automated testing is planned for future development.

## Future Improvements

- PostgreSQL database integration
- SQLAlchemy ORM
- Authentication and authorization with JWT
- Client ownership and access control
- Pagination, filtering, and search
- Automated testing with Pytest
- Docker support
- Production deployment

## Author

**Miraj Khan**

Computer Science & Engineering Student | Backend Development | Software & AI Engineering

=======
# ClientFlow
A RESTful Client Management API built with Python and FastAPI, featuring CRUD operations, Pydantic validation, partial updates, and structured error handling.
>>>>>>> 1c0aa3e899185d3e0ce47bb3d15175f620d1caf4
