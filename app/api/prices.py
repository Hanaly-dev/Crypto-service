from fastapi import APIRouter, Query, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services.price_service import PriceService
from pydantic import BaseModel

router = APIRouter(prefix="/prices", tags=["Prices"])

class PriceOut(BaseModel):
    ticker: str
    price: float
    timestamp: int

@router.get("/", response_model=List[PriceOut])
def get_all(ticker: str = Query(...), db: Session = Depends(get_db)):
    service = PriceService(db)
    result = service.get_all(ticker)
    if not result:
        raise HTTPException(status_code=404, detail="Ticker not found")
    return result

@router.get("/latest", response_model=PriceOut)
def get_latest(ticker: str = Query(...), db: Session = Depends(get_db)):
    service = PriceService(db)
    result = service.get_latest(ticker)
    if not result:
        raise HTTPException(status_code=404, detail="Ticker not found")
    return result

@router.get("/by-date", response_model=List[PriceOut])
def get_by_date(
    ticker: str = Query(...),
    from_ts: int = Query(...),
    to_ts: int = Query(...),
    db: Session = Depends(get_db)
):
    service = PriceService(db)
    result = service.get_by_date(ticker, from_ts, to_ts)
    if not result:
        raise HTTPException(status_code=404, detail="No data in range")
    return result
