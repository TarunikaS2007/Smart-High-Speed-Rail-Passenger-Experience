# Smart High-Speed Rail Passenger Experience

This project is a simple Flask application that displays rail passenger analytics, including satisfaction scores, wait times, and on-time service performance.

## Project structure

- `app/` contains the Flask app and frontend assets
- `data/` contains CSV data used by the dashboard
- `tests/` contains API and page smoke tests

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app/app.py
```
Smart High-Speed Rail Passenger Experience System
Then open http://localhost:5000 in your browser.

## Run with Docker

```bash
docker-compose up --build
```

## Tests

```bash
pytest
```
