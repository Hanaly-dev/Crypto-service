from fastapi import FastAPI
from app.api.prices import router  
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Crypto Price Service",
    description="API для получения и хранения цен BTC/ETH с биржи Deribit",
    version="1.0.0"
)

app.include_router(router)
