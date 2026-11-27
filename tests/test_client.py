from avcicms.client import AvciCMS, AsyncAvciCMS


def test_sync_client_publishable_headers():
    cms = AvciCMS(
        client_id="uuid-1234",
        api_key="pk_live_test",
        language="tr",
        base_url="https://api.avcicms.com/v1",
    )
    assert cms.base_url == "https://api.avcicms.com"
    assert cms._client.headers["x-avcicms-client"] == "uuid-1234"
    assert cms._client.headers["x-avcicms-api-key"] == "pk_live_test"
    assert cms._client.headers["x-avcicms-language"] == "tr"
    assert "x-avcicms-secret-key" not in cms._client.headers
    assert "x-project-id" not in cms._client.headers


def test_async_client_secret_headers():
    cms = AsyncAvciCMS(
        client_id="uuid-5678",
        secret_key="sk_live_secret",
        access_token="jwt_token",
    )
    assert cms.base_url == "https://api.avcicms.com"
    assert cms._client.headers["x-avcicms-client"] == "uuid-5678"
    assert cms._client.headers["x-avcicms-secret-key"] == "sk_live_secret"
    assert cms._client.headers["Authorization"] == "Bearer jwt_token"
    assert "x-avcicms-api-key" not in cms._client.headers
