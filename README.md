# FastPro

A simple FastAPI CRUD application for managing student records.

## Structure

- `app/main.py` - application entry point
- `app/api/v1/students.py` - student CRUD routes
- `app/models/student.py` - SQLAlchemy table definition
- `app/schemas/student.py` - Pydantic request/response schemas
- `app/core/config.py` - configuration from `.env`
- `alembic/` - Alembic migration configuration and migrations

## Setup

1. Install dependencies with Poetry:
   ```bash
   poetry install
   ```

2. Run Alembic migrations:
   ```bash
   poetry run alembic upgrade head
   ```

3. Start the app:
   ```bash
   poetry run uvicorn app.main:app --reload
   ```

## API Endpoints

- `POST /students/` - create a student
- `GET /students/` - list students
- `GET /students/{student_id}` - get student details
- `PUT /students/{student_id}` - update student
- `DELETE /students/{student_id}` - delete student

## Notes

- The project is ready for Docker, Kubernetes, and CI/CD additions.
- Add tests under `tests/` and GitHub Actions workflows later.
- Use `Dockerfile` and Kubernetes manifests once you are ready to containerize.

## CI / GitHub Actions

A sample workflow is provided in `.github/workflows/ci.yml`.
It installs dependencies, runs migrations, and executes the test suite.
