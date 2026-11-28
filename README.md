# AI Language Translator (Full-Stack)

A full-stack multilingual translation web application built with **Django REST Framework**, **PostgreSQL**, and **React (Vite)**. It supports smart text chunking for long paragraphs, SHA-256 hash caching to avoid redundant API calls, and JWT-authenticated translation history.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework, SimpleJWT, `translate`
- **Database:** PostgreSQL (`psycopg2-binary`, `dj-database-url`)
- **Frontend:** React, Vite, JavaScript (ES6+), CSS3
- **Testing:** Django `TestCase` with `unittest.mock`

## Project Structure
```text
translator-fullstack/
├── backend/          # Django REST API, chunking/caching services, models & unit tests
└── frontend/         # React + Vite single-page application
```
