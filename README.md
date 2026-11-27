# AI Language Translator (Full-Stack)

A full-stack multilingual translation web application built with **Django REST Framework**, **PostgreSQL**, and **React (Vite)**. It supports smart text chunking for long paragraphs, SHA-256 hash caching to avoid redundant API calls, and JWT-authenticated translation history.

## Key Features
- **Multi-Language Translation:** Translate text across 13+ languages with clean error handling and validation.
- **Smart Sentence Chunking:** Automatically splits long paragraphs at sentence boundaries (up to 450 characters per chunk) without cutting words mid-sentence.
- **SHA-256 Translation Caching:** Checks PostgreSQL for previously translated text hashes to serve instant cached responses without external API calls.
- **JWT User Authentication:** Secure user registration, login (`SimpleJWT`), and token refresh flow.
- **Personal Translation History:** Authenticated users can view paginated translation history and delete individual entries.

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

## How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com
cd translator-fullstack
```

### 2. Backend Setup (Django + PostgreSQL)
1. Create a PostgreSQL database named `translator`.
2. Set up the virtual environment and install dependencies:
   ```bash
   cd backend
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   ```
3. Configure your database password in `backend/language/settings.py` (or set `DATABASE_URL`), then run migrations:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   The API will run at `http://127.0.0`.

### 3. Frontend Setup (React + Vite)
1. Open a new terminal and navigate to `frontend`:
   ```bash
   cd frontend
   npm install
   ```
2. Create a `.env` file inside `frontend/` with:
   ```env
   VITE_API_URL=http://127.0.0.1/api
   ```
3. Start the React development server:
   ```bash
   npm run dev
   ```
   Open `http://localhost:5173/` in your browser.

## Running Unit Tests
```bash
cd backend
python manage.py test
```
