# Listings & Matching (PropTech POC)

FastAPI + SQLAlchemy (PostgreSQL) for listings; basic matching/trust scoring.
Optional **DynamoDB** (boto3) for key-value attributes.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Endpoints
- `POST /listings` create
- `GET /listings/{id}` fetch
- `POST /match` compute matching score between listing and user prefs
