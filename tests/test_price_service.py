import pytest
import asyncio
from unittest.mock import AsyncMock
from app.services.price_service import PriceService

@pytest.mark.asyncio
async def test_fetch_and_save(monkeypatch):
    service = PriceService()

    async def mock_get_price(ticker):
        return 50000

    monkeypatch.setattr(service.client, "get_price", mock_get_price)
    
    saved = {}
    service.repo.create = lambda ticker, price, timestamp: saved.update({"ticker": ticker, "price": price, "timestamp": timestamp})
    
    service.fetch_and_save("btc_usd")
    
    assert saved["ticker"] == "btc_usd"
    assert saved["price"] == 50000
