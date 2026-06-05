# Flask Health API

A minimal Flask application exposing a single `GET /health` endpoint that returns HTTP 200.

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the server**
   ```bash
   python app.py
   ```

3. **Verify health**
   ```bash
   curl http://localhost:5000/health
   ```

## Running with Docker

```bash
docker build -t health-api .
docker run -p 5000:5000 health-api
```

## Testing

```bash
pytest
```
