# 🧳 Travel Planner API (Django REST Framework)

## Overview

Travel Planner is a RESTful API service for managing travel projects and places to visit.  
It allows users to create travel plans, attach places from a third-party API, add notes, and track visited locations.

A project represents a collection of places a traveller wants to visit.  
Each project can contain **1 to 10 places**. When all places are marked as visited, the project is automatically considered completed.

---

## 🚀 Tech Stack

- Python 3.13
- Django
- Django REST Framework
- SQLite (default DB)
- Docker (optional deployment)
- Art Institute of Chicago API

---

## 📌 Features

### Travel Projects
- Create a travel project (name, description, start date)
- List all projects
- Retrieve a single project
- Update project information
- Delete project (restricted if any place is visited)
- Automatic `completed` status based on places

---

### Project Places
- Add places from external API (Art Institute of Chicago)
- Add multiple places during project creation
- List all places in a project
- Retrieve single place
- Update place:
  - notes
  - visited status
- Prevent duplicate places per project
- Maximum **10 places per project**

---

## 🌍 External API

This project integrates with the **Art Institute of Chicago API**:

- Base URL: https://api.artic.edu/api/v1/artworks
- Used for validating and retrieving artwork data before saving it to a project

Example request:
```http
GET https://api.artic.edu/api/v1/artworks/{id}
```

##  API Endpoints

### Projects

| Method | Endpoint              | Description       |
| ------ | --------------------- | ----------------- |
| GET    | `/api/projects/`      | List all projects |
| POST   | `/api/projects/`      | Create project    |
| GET    | `/api/projects/{id}/` | Get project       |
| PATCH  | `/api/projects/{id}/` | Update project    |
| DELETE | `/api/projects/{id}/` | Delete project    |

### Project Places

| Method | Endpoint                                        | Description  |
| ------ | ----------------------------------------------- | ------------ |
| GET    | `/api/projects/{project_id}/places/`            | List places  |
| POST   | `/api/projects/{project_id}/places/`            | Add place    |
| GET    | `/api/projects/{project_id}/places/{place_id}/` | Get place    |
| PATCH  | `/api/projects/{project_id}/places/{place_id}/` | Update place |

##  ⚙️ Rules

- Maximum 10 places per project
- Project cannot be deleted if any place is marked as visited
- Duplicate external_id per project is not allowed
- Place must exist in external API before saving
- Project is marked as completed when all places are visited

## 🐳 Run with Docker

```bash
docker compose up --build
```

Then open:
```text
http://127.0.0.1:8000/api/projects/
```

## 📦 Run locally

```bash
git clone https://github.com/VladimirDolhyi/travel-planner.git
cd travel-planner
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 📖 API Documentation

### Swagger UI:

```text
http://127.0.0.1:8000/api/doc/swagger/
```

### ReDoc::

```text
http://127.0.0.1:8000/api/doc/redoc/
```

## ✅ Project Status

- CRUD for projects
- Nested project places
- External API validation
- Docker support
- API documentation
