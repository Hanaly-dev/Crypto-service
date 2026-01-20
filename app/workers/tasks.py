from celery.schedules import crontab
from app.core.celery_app import celery_app
from app.services.price_service import PriceService
from app.db.session import SessionLocal
import logging

TICKERS = ["btc_usd", "eth_usd"]
logger = logging.getLogger(__name__)

@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(
        crontab(minute="*/1"),
        fetch_prices.s()
    )

@celery_app.task
def fetch_prices():
    db = SessionLocal()  
    service = PriceService(db)
    for ticker in TICKERS:
        try:
            service.fetch_and_save(ticker)
            logger.info(f"Saved price for {ticker}")
        except Exception as e:
            logger.error(f"Error fetching price for {ticker}: {e}")
    db.close()
