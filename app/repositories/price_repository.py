from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db.models import Price
from typing import List, Optional
import time

class PriceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, ticker: str, price: float, timestamp: Optional[int] = None) -> Price:
        if timestamp is None:
            timestamp = int(time.time()) 
        obj = Price(ticker=ticker, price=price, timestamp=timestamp)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def get_all(self, ticker: str) -> List[Price]:
        result = self.db.execute(select(Price).where(Price.ticker == ticker))
        return result.scalars().all()

    def get_latest(self, ticker: str) -> Optional[Price]:
        result = self.db.execute(
            select(Price)
            .where(Price.ticker == ticker)
            .order_by(Price.timestamp.desc())
            .limit(1)
        )
        return result.scalar_one_or_none()

    def get_by_date(self, ticker: str, start: int, end: int) -> List[Price]:
        result = self.db.execute(
            select(Price).where(
                Price.ticker == ticker,
                Price.timestamp.between(start, end)
            )
        )
        return result.scalars().all()
