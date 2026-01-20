import aiohttp
import asyncio

class DeribitClient:
    URL = "https://www.deribit.com/api/v2/public/get_index_price"

    def __init__(self):
        self._session = None

    async def _get_session(self):
        if not self._session:
            self._session = aiohttp.ClientSession()
        return self._session

    async def get_price(self, ticker: str) -> float:
        session = await self._get_session()
        async with session.get(self.URL, params={"index_name": ticker}) as response:
            data = await response.json()
            return data["result"]["index_price"]

    def get_price_sync(self, ticker: str) -> float:
        return asyncio.run(self.get_price(ticker))

    async def close(self):
        if self._session:
            await self._session.close()
            self._session = None
