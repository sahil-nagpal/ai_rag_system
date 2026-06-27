import httpx


class HTTPClient:

    def __init__(self):

        self.client = httpx.AsyncClient(
            timeout=30.0
        )

    async def get(self, url: str, params: dict = None):

        response = await self.client.get(
            url,
            params=params
        )

        response.raise_for_status()

        return response.json()

    async def post(
        self,
        url: str,
        json: dict = None
    ):

        response = await self.client.post(
            url,
            json=json
        )

        response.raise_for_status()

        return response.json()

    async def close(self):

        await self.client.aclose()


http_client = HTTPClient()