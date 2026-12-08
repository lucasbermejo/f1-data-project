# F1 Data Project

A Formula 1 web application built with **Flask**: server-rendered pages to manage circuits, teams and users, plus a documented **REST API** with validation, caching of an external weather API and **OpenTelemetry** tracing.

Individual project for the web technologies course, BSc in Data Engineering and Systems, Universidad Politécnica de Madrid (2025-26). It was built step by step over the course's five lab assignments. This repository holds the final version.

> The interface and the code comments are in Spanish.

## Screenshots

| Home | Circuits |
|---|---|
| ![Home page](docs/screenshots/home.png) | ![Circuit list](docs/screenshots/circuitos.png) |

| Circuit detail | Teams |
|---|---|
| ![Circuit detail](docs/screenshots/circuito.png) | ![Team list](docs/screenshots/escuderias.png) |

| About | API documentation (Swagger UI) |
|---|---|
| ![About page](docs/screenshots/about.png) | ![Swagger UI](docs/screenshots/apidocs.png) |

The screenshots use sample data. Third-party photos (drivers, cars, circuits) are not included in this repository: the site uses neutral placeholders in their place, and circuit images are whatever the user uploads through the form.

## Features

**Web application**
- MVC structure with Flask **blueprints** for circuits, teams, users and authentication, and Jinja2 templates with a shared layout and custom 404/500 pages.
- **MySQL** database through SQLAlchemy, with **Alembic migrations** (Flask-Migrate) and a `flask seed` command that loads sample data.
- **Authentication** with hashed passwords (Werkzeug) and **role-based access control** (`admin` / `user`) implemented with decorators.
- **Image uploads** with extension checks, unique file names and automatic thumbnails (Pillow).

**REST API (`/api/v1/circuitos`)**
- Full CRUD (`GET`, `POST`, `PUT`, `DELETE`) with request and response validation through **Pydantic DTOs**.
- **OpenAPI 3** specification (`app/openapi.yaml`) served with Swagger UI (flasgger).
- An asynchronous call to the [Open-Meteo](https://open-meteo.com/) API with `httpx`, cached in memory for 10 minutes with `aiocache`.
- **Observability:** OpenTelemetry traces exported over OTLP, and logs that include the trace and span IDs.
- A typed Python client generated from the spec with `openapi-python-client` (`client/api_circuitos/`), plus an example script (`client/client.py`).

## Project structure

```
app/
├── app.py              # app setup: config, blueprints, Swagger, CLI
├── blueprints/         # circuitos, escuderias, usuarios, auth, api_v1
├── models/             # SQLAlchemy models, migrations and seeders
├── dtos/               # Pydantic DTOs for the API
├── access_control.py   # session and role decorators
├── handle_files.py     # image upload and thumbnail decorators
├── logger.py           # logging with OpenTelemetry trace IDs
├── otel_config.py      # OpenTelemetry tracer setup
├── openapi.yaml        # API specification
├── templates/          # Jinja2 templates
└── public/             # static files (CSS, fonts, images)
client/                 # generated API client and example
```

## How to run

Requirements: Python 3.12 or earlier (the pinned versions in `requirements.txt` do not build on 3.13) and a MySQL server.

```bash
pip install -r requirements.txt

# database connection (the app creates the database if it does not exist)
export DATABASE_URL="mysql+mysqlconnector://USER:PASSWORD@localhost/f1_data_project"
export SECRET_KEY="change-me"

cd app
flask --app app db upgrade --directory models/migrations
flask --app app seed
python app.py
```

The app runs at `http://127.0.0.1:5000` and the API documentation at `http://127.0.0.1:5000/apidocs`. The seed creates two demo users: `admin@f1.com` and `invitado@f1.com`, both with password `1234`.

To see the traces, run an OTLP collector (for example Jaeger) on `localhost:4317`.

## Author

Lucas Bermejo Martín
