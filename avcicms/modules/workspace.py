import httpx
from typing import Any, Optional


class WorkspaceModule:
    def __init__(self, client: httpx.Client):
        self._client = client

    def get_settings(self, language: Optional[str] = None) -> Any:
        headers = {"x-avcicms-language": language} if language else None
        response = self._client.get("/v1/workspace/theme", headers=headers)
        return response.json()

    def get_menus(self, language: Optional[str] = None) -> Any:
        headers = {"x-avcicms-language": language} if language else None
        response = self._client.get("/v1/menu", headers=headers)
        return response.json()


class AsyncWorkspaceModule:
    def __init__(self, client: httpx.AsyncClient):
        self._client = client

    async def get_settings(self, language: Optional[str] = None) -> Any:
        headers = {"x-avcicms-language": language} if language else None
        response = await self._client.get("/v1/workspace/theme", headers=headers)
        return response.json()

    async def get_menus(self, language: Optional[str] = None) -> Any:
        headers = {"x-avcicms-language": language} if language else None
        response = await self._client.get("/v1/menu", headers=headers)
        return response.json()
