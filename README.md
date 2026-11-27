# AVCI CMS Python SDK (`avcicms`)

Official synchronous and asynchronous Python SDK for AVCI CMS REST APIs using the `x-avcicms-*` header standard.

## Installation

```bash
pip install avcicms
```

## Quick Start

```python
from avcicms import AvciCMS

cms = AvciCMS(
    client_id="YOUR_WORKSPACE_CLIENT_UUID",
    secret_key="sk_live_...",  # Server-side: sent via x-avcicms-secret-key
    language="tr",
)

posts = cms.content.find_many("blog")
menus = cms.workspace.get_menus()
```

### Async Usage

```python
from avcicms import AsyncAvciCMS

cms = AsyncAvciCMS(
    client_id="YOUR_WORKSPACE_CLIENT_UUID",
    api_key="pk_live_...",  # Client/public: sent via x-avcicms-api-key
    language="en",
)

settings = await cms.workspace.get_settings()
```
