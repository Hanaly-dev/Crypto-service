from sqlalchemy import Column, Integer, String, Numeric, BigInteger
from app.db.base import Base
from datetime import datetime
from sqlalchemy.sql.sqltypes import DateTime
import time

class Price(Base):
    __tablename__ = "prices"

    id = Column(Integer, primary_key=True)
    ticker = Column(String(10), index=True, nullable=False)
    price = Column(Numeric(18, 8), nullable=False)
    timestamp = Column(BigInteger, index=True, nullable=False, default=lambda: int(time.time()))

    def __repr__(self):
        return f"<Price(ticker={self.ticker}, price={self.price}, timestamp={self.timestamp})>"

