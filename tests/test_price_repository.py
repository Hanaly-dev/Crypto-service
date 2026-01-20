import time
from app.repositories.price_repository import PriceRepository

def test_create_and_get_all(db_session):
    repo = PriceRepository()
    repo.SessionLocal = lambda: db_session

    repo.create("btc_usd", 30000, int(time.time()))
    repo.create("btc_usd", 31000, int(time.time()))

    all_prices = repo.get_all("btc_usd")
    assert len(all_prices) == 2
    assert all_prices[0].ticker == "btc_usd"
