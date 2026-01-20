import time
from sqlalchemy.orm import Session
from app.repositories.price_repository import PriceRepository
from app.services.deribit_client import DeribitClient

class PriceService:
    def __init__(self, db: Session):
        self.repo = PriceRepository(db)
        self.client = DeribitClient()

    def fetch_and_save(self, ticker: str):
        price = self.client.get_price_sync(ticker)
        return self.repo.create(ticker, price)

    def get_all(self, ticker: str):
        return self.repo.get_all(ticker)

    def get_latest(self, ticker: str):
        return self.repo.get_latest(ticker)

    def get_by_date(self, ticker: str, start: int, end: int):
        return self.repo.get_by_date(ticker, start, end)
