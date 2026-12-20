# Taxi

A minimal, open-source taxi dispatch API built with FastAPI. Early-stage project from Uzbekistan:
drivers register, passengers request rides, and the nearest free driver is assigned automatically.
Fares are estimated in UZS.

## Features
- Driver registration and live location updates
- Nearest-driver matching (haversine distance)
- Fare estimation (base fee + per-km price)
- Ride lifecycle: assigned -> completed (driver becomes available again)

## Run
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs for interactive API docs.

## Test
```bash
pytest
```

## Roadmap
- [ ] Persistent storage (SQLite/PostgreSQL)
- [ ] Authentication for drivers and passengers
- [ ] Uzbek / Russian / English API messages
- [ ] Simple web map front-end

## Contributing
Issues and pull requests are welcome.

## License
MIT
