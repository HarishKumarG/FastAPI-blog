# FastAPI Blog (Pydantic v2) - Ready to run

## Quick start (local with Docker)

1. Copy `.env.example` to `.env` and edit values if needed.
2. Build and run with Docker Compose:
   ```
   docker-compose up --build
   ```
3. Open http://localhost:8000/docs to see the API docs.

## Quick start (local without Docker)

1. Create a virtualenv and activate it:
   ```
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and edit.
3. Ensure PostgreSQL is running and DATABASE_URL is correct.
4. Run the app:
   ```
   uvicorn app.main:app --reload
   ```

## Notes

- This project uses **Pydantic v2** (model_config / from_attributes) so it works with Python 3.12.
- Uses synchronous SQLAlchemy for broader compatibility.
- For production, replace `Base.metadata.create_all` with Alembic migrations.
- The code includes inline comments to help you learn; explore `app/routers`, `app/crud`, `app/schemas`, and `app/models`.
