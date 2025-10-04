# STEM-Genius — Flask Backend for Frontend

A small Flask backend intended to serve as the API for the STEM-Genius front-end project. Provides REST endpoints, JSON responses, and simple auth-ready structure so the front end can consume data during development.

## Features
- Lightweight Flask app
- JSON API endpoints for frontend consumption
- CORS enabled for local development
- Ready for environment-based configuration
- Simple structure that is easy to extend

## Prerequisites
- Python 3.8+
- pip
- (Optional) virtualenv or venv

## Quickstart (Windows / macOS / Linux)
1. Clone the parent repo and open this folder:
    - cd /c:/Users/Kalule/Desktop/STEM-Genius/Front\ end/flaskbackendforfrontend
2. Create and activate a virtual environment:
    - python -m venv .venv
    - Windows (PowerShell): .\.venv\Scripts\Activate.ps1
    - macOS/Linux: source .venv/bin/activate
3. Install dependencies:
    - pip install -r requirements.txt
4. Set environment variables and run:
    - Windows (PowerShell):
      - $env:FLASK_APP="app.py"
      - $env:FLASK_ENV="development"
      - flask run
    - macOS/Linux:
      - export FLASK_APP=app.py
      - export FLASK_ENV=development
      - flask run
5. By default the app will run at http://127.0.0.1:5000

## Configuration
- Use a .env file or standard environment variables to configure keys like DATABASE_URL, SECRET_KEY, and CORS origins.
- Example .env:
  - SECRET_KEY=your_secret_key
  - DATABASE_URL=sqlite:///data.db
  - CORS_ORIGINS=http://localhost:3000

## Example API
- GET /api/health
  - Returns: { "status": "ok" }
- GET /api/items
  - Returns list of items used by the frontend
- POST /api/items
  - Accepts JSON body to create a new item

Example curl:
curl -X GET http://127.0.0.1:5000/api/health

Adjust or add endpoints in app.py / blueprint modules as needed.

## Development notes
- Keep controllers small and return JSON using Flask's jsonify.
- Add unit tests under tests/ and run with pytest.
- Use flask run for development and a WSGI server (gunicorn / waitress) for production.

## Docker (optional)
- Add a Dockerfile and docker-compose.yml if you want containerized local development.
- Example run: docker build -t stem-backend . && docker run -p 5000:5000 stem-backend

## Contributing
- Create branches per feature, open PRs against main, keep changes small and focused.

## License
MIT — see LICENSE file or add one to the repo.

<!-- Update README with project-specific details, endpoints and environment variables as you implement them. -->