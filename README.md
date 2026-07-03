# Library Management App

Full stack library management platform with a React front end and a FastAPI back end. It tracks book inventory, borrowing history, and member roles so you can prototype typical library workflows in one repo.

## Features

- **Book catalog with availability** that keeps track of total and available copies.
- **Borrow/return workflow** that creates borrow records, enforces copy limits, and records timestamps + status.
- **Simple membership roles (admin/member)** captured in the backend for future permissions.
- **React + Vite UI** that displays catalog data, lets you add books, and borrow/return straight from the browser.

## Tech stack

| Layer | Frameworks / Libraries |
| --- | --- |
| Front-end | React 18, Vite, Axios |
| API | FastAPI, SQLModel |
| Data | SQLite (local `library.db`) |

## Getting started

### Backend (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # use `.\.venv\Scripts\activate` on Windows
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

The API spins up on `http://localhost:8000` by default. It seeds a few demo books and a librarian user on first run.

### Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

The Vite dev server runs on `http://localhost:5173`. It hits the FastAPI backend defined in `App.jsx`.

## Repository layout

```
frontend/    # React + Vite single-page app
backend/     # FastAPI service with SQLModel models
```

## Next steps

- Replace SQLite with PostgreSQL + Alembic migrations for production readiness.
- Add authentication/authorization for admin vs member workflows.
- Deploy the React build to a CDN and FastAPI to your chosen cloud provider.
