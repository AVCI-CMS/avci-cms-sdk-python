import httpx
from typing import Optional

from .exceptions import handle_response_error
from .modules.content import ContentModule, AsyncContentModule
from .modules.workspace import WorkspaceModule, AsyncWorkspaceModule
from .modules.attribute import AttributeModule, AsyncAttributeModule
from .modules.custom_form import CustomFormModule, AsyncCustomFormModule
from .modules.basket import BasketModule, AsyncBasketModule
from .modules.order import OrderModule, AsyncOrderModule
from .modules.user import UserModule, AsyncUserModule
from .modules.merchant import MerchantModule, AsyncMerchantModule
from .modules.brand import BrandModule, AsyncBrandModule
from .modules.organization import OrganizationModule, AsyncOrganizationModule
from .modules.static import StaticModule, AsyncStaticModule
from .modules.team import TeamModule, AsyncTeamModule
from .modules.place import PlaceModule, AsyncPlaceModule

AVCICMS_CLIENT_HEADER = "x-avcicms-client"
AVCICMS_API_KEY_HEADER = "x-avcicms-api-key"
AVCICMS_SECRET_KEY_HEADER = "x-avcicms-secret-key"
CONTENT_LANGUAGE_HEADER = "x-avcicms-language"


def _normalize_base_url(raw: Optional[str]) -> str:
    origin = (raw or "https://api.avcicms.com").rstrip("/")
    if origin.lower().endswith("/v1"):
        return origin[:-3]
    return origin


def _build_headers(
    client_id: Optional[str],
    api_key: Optional[str],
    secret_key: Optional[str],
    language: Optional[str],
    access_token: Optional[str],
) -> dict[str, str]:
    headers: dict[str, str] = {}
    if client_id:
        headers[AVCICMS_CLIENT_HEADER] = client_id
    if secret_key:
        headers[AVCICMS_SECRET_KEY_HEADER] = secret_key
    elif api_key:
        headers[AVCICMS_API_KEY_HEADER] = api_key
    if language:
        headers[CONTENT_LANGUAGE_HEADER] = language
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    return headers


def response_hook(response: httpx.Response):
    handle_response_error(response)


async def async_response_hook(response: httpx.Response):
    handle_response_error(response)


class AvciCMS:
    def __init__(
        self,
        client_id: Optional[str] = None,
        api_key: Optional[str] = None,
        secret_key: Optional[str] = None,
        language: Optional[str] = None,
        access_token: Optional[str] = None,
        base_url: Optional[str] = None,
        project_id: Optional[str] = None,
    ):
        self.client_id = client_id or project_id or ""
        self.api_key = api_key
        self.secret_key = secret_key
        self.language = language
        self.access_token = access_token
        self.base_url = _normalize_base_url(base_url)

        headers = _build_headers(
            client_id=self.client_id,
            api_key=self.api_key,
            secret_key=self.secret_key,
            language=self.language,
            access_token=self.access_token,
        )

        self._client = httpx.Client(
            base_url=self.base_url,
            headers=headers,
            event_hooks={"response": [response_hook]},
        )
        self._http = self._client

        self.content = ContentModule(self._client)
        self.workspace = WorkspaceModule(self._client)
        self.attribute = AttributeModule(self._client)
        self.custom_form = CustomFormModule(self._client)
        self.basket = BasketModule(self._client)
        self.order = OrderModule(self._client)
        self.user = UserModule(self)
        self.merchant = MerchantModule(self)
        self.brand = BrandModule(self)
        self.organization = OrganizationModule(self)
        self.static = StaticModule(self)
        self.team = TeamModule(self)
        self.place = PlaceModule(self)


class AsyncAvciCMS:
    def __init__(
        self,
        client_id: Optional[str] = None,
        api_key: Optional[str] = None,
        secret_key: Optional[str] = None,
        language: Optional[str] = None,
        access_token: Optional[str] = None,
        base_url: Optional[str] = None,
        project_id: Optional[str] = None,
    ):
        self.client_id = client_id or project_id or ""
        self.api_key = api_key
        self.secret_key = secret_key
        self.language = language
        self.access_token = access_token
        self.base_url = _normalize_base_url(base_url)

        headers = _build_headers(
            client_id=self.client_id,
            api_key=self.api_key,
            secret_key=self.secret_key,
            language=self.language,
            access_token=self.access_token,
        )

        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers=headers,
            event_hooks={"response": [async_response_hook]},
        )
        self._http = self._client

        self.content = AsyncContentModule(self._client)
        self.workspace = AsyncWorkspaceModule(self._client)
        self.attribute = AsyncAttributeModule(self._client)
        self.custom_form = AsyncCustomFormModule(self._client)
        self.basket = AsyncBasketModule(self._client)
        self.order = AsyncOrderModule(self._client)
        self.user = AsyncUserModule(self)
        self.merchant = AsyncMerchantModule(self)
        self.brand = AsyncBrandModule(self)
        self.organization = AsyncOrganizationModule(self)
        self.static = AsyncStaticModule(self)
        self.team = AsyncTeamModule(self)
        self.place = AsyncPlaceModule(self)
