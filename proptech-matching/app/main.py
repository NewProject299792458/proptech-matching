from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from .models import Base, Listing

DATABASE_URL = "sqlite+pysqlite:///:memory:"  # swap to postgres for real POC
engine = create_engine(DATABASE_URL, echo=False, future=True)
Base.metadata.create_all(engine)

app = FastAPI(title="PropTech Matching POC")

class ListingIn(BaseModel):
    title: str
    city: str
    price: float
    rooms: int

class Prefs(BaseModel):
    city: str | None = None
    max_price: float | None = None
    min_rooms: int | None = None

@app.post("/listings")
def create_listing(l: ListingIn):
    with Session(engine) as s:
        obj = Listing(**l.model_dump())
        s.add(obj)
        s.commit()
        s.refresh(obj)
        return {"id": obj.id}

@app.get("/listings/{lid}")
def get_listing(lid: int):
    with Session(engine) as s:
        obj = s.get(Listing, lid)
        if not obj:
            raise HTTPException(status_code=404)
        return {"id": obj.id, "title": obj.title, "city": obj.city, "price": obj.price, "rooms": obj.rooms}

@app.post("/match")
def match(p: Prefs, lid: int):
    with Session(engine) as s:
        obj = s.get(Listing, lid)
        if not obj:
            raise HTTPException(status_code=404)
        score = 0.0
        if p.city and p.city.lower() == obj.city.lower():
            score += 0.4
        if p.max_price and obj.price <= p.max_price:
            score += 0.3
        if p.min_rooms and obj.rooms >= p.min_rooms:
            score += 0.3
        trust = min(0.5 + score * 0.5, 1.0)
        return {"listing_id": lid, "match_score": round(score, 3), "trust_score": round(trust, 3)}
