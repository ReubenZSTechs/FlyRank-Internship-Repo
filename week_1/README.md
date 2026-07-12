# mini-api

The smallest possible JSON backend: two GET endpoints, built with FastAPI.

## Endpoints

| Method | Path                | Response                          |
|--------|---------------------|------------------------------------|
| GET    | `/api/hello`        | `{"message": "Hello, world!"}`     |
| GET    | `/api/hello/{name}` | `{"message": "Hello, <name>!"}`    |

## Setup

```bash
pip install -r requirements.txt
```

## Run it

```bash
cd week_1
python -m main
```

Serves on `http://localhost:8000`.

## Call it with curl

```bash
curl http://localhost:8000/api/hello
curl http://localhost:8000/api/hello/Reuben
```

## Call it from a browser

With the server running, just open these URLs directly:

- http://localhost:8000/api/hello
- http://localhost:8000/api/hello/Reuben

Or check out the auto-generated interactive docs at http://localhost:8000/docs.

## Run the tests

Tests use FastAPI's `TestClient`, so they call the app directly in-process —
no server needs to be running first.

```bash
python -m pytest -v
```

There are three tests included. 1) Testing the hello endpoint, 2) Testing the hello/{name} endpoint with two different inputs, and 3) Testing an unknown endpoint. Expected results are three units returning successful tests