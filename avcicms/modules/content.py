import httpx
from typing import Any, Optional
from urllib.parse import quote


class ContentModule:
    def __init__(self, client: httpx.Client):
        self._client = client

    def find_many(self, model_slug: str, language: Optional[str] = None, **params: Any) -> Any:
        slug = model_slug.lstrip("/")
        headers = {"x-avcicms-language": language} if language else None
        response = self._client.get(f"/v1/{slug}", params=params or None, headers=headers)
        return response.json()

    def find_one(self, model_slug: str, id_or_slug: str, language: Optional[str] = None, **params: Any) -> Any:
        slug = model_slug.lstrip("/")
        safe_id = quote(str(id_or_slug), safe="")
        headers = {"x-avcicms-language": language} if language else None
        response = self._client.get(f"/v1/{slug}/{safe_id}", params=params or None, headers=headers)
        return response.json()


class AsyncContentModule:
    def __init__(self, client: httpx.AsyncClient):
        self._client = client

    async def find_many(self, model_slug: str, language: Optional[str] = None, **params: Any) -> Any:
        slug = model_slug.lstrip("/")
        headers = {"x-avcicms-language": language} if language else None
        response = await self._client.get(f"/v1/{slug}", params=params or None, headers=headers)
        return response.json()

    async def find_one(self, model_slug: str, id_or_slug: str, language: Optional[str] = None, **params: Any) -> Any:
        slug = model_slug.lstrip("/")
        safe_id = quote(str(id_or_slug), safe="")
        headers = {"x-avcicms-language": language} if language else None
        response = await self._client.get(f"/v1/{slug}/{safe_id}", params=params or None, headers=headers)
        return response.json()
