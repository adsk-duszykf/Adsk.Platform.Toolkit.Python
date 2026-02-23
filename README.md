# Autodesk Platform Services SDK for Python

A collection of Python SDKs for [Autodesk Platform Services (APS)](https://aps.autodesk.com/), featuring a [Fluent API](https://dzone.com/articles/java-fluent-api) derived from the official [OpenAPI specifications](https://swagger.io/specification/) and generated using [Microsoft Kiota](https://learn.microsoft.com/en-us/openapi/kiota/overview).

## Packages

| Package | PyPI | Description | Status |
|---------|------|-------------|--------|
| [adsk-platform-httpclient](packages/autodesk-common-httpclient/) | `pip install adsk-platform-httpclient` | Shared HTTP client and authentication utilities | Alpha |
| [adsk-platform-acc](packages/autodesk-acc/) | `pip install adsk-platform-acc` | Autodesk Construction Cloud (ACC) SDK | Alpha |

## Quick Start

```python
from autodesk_acc import ACCClient

# Provide an async function that returns the access token
async def get_access_token() -> str:
    return "YOUR_ACCESS_TOKEN"

# Initialize the ACC client
acc_client = ACCClient(get_access_token)

# Use the fluent API — it mirrors the REST endpoint structure:
# https://developer.api.autodesk.com / construction / issues / v1 / projects / {id} / issues  (GET)
#                         acc_client . issues                       . projects [ id ] . issues . get()
issues = await acc_client.issues.projects[project_id].issues.get()
```

## Project Structure

```
Python/
├── packages/
│   ├── autodesk-common-httpclient/   # Shared: authentication, HTTP factory
│   │   ├── pyproject.toml
│   │   └── src/autodesk_common_httpclient/
│   │
│   ├── autodesk-acc/                 # ACC (Autodesk Construction Cloud)
│   │   ├── pyproject.toml
│   │   └── src/autodesk_acc/
│   │
│   ├── (future: autodesk-data-management/)
│   ├── (future: autodesk-model-derivative/)
│   └── (future: autodesk-authentication/)
│
├── scripts/
│   └── add_init_files.py             # Post-Kiota generation helper
│
├── .venv/                            # Virtual environment (not committed)
├── LICENSE
└── README.md
```

Each package under `packages/` has its own `pyproject.toml` and is independently publishable to PyPI.

## Development Setup

```bash
# Create virtual environment
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux

# Install packages in development mode
pip install -e packages/autodesk-common-httpclient
pip install -e packages/autodesk-acc

# After regenerating Kiota code, run:
python scripts/add_init_files.py
```

## Building and Publishing

```bash
# Build a specific package
python -m build packages/autodesk-common-httpclient
python -m build packages/autodesk-acc

# Upload to PyPI
python -m twine upload packages/autodesk-common-httpclient/dist/*
python -m twine upload packages/autodesk-acc/dist/*
```

## Motivations

See the [C# SDK README](../Csharp/README.md) for detailed motivations and background on the Kiota-based SDK generation approach.

## Documentation

- [ACC API Documentation](https://aps.autodesk.com/en/docs/acc/v1/overview/)
- [Autodesk Platform Services](https://aps.autodesk.com/)
- [Microsoft Kiota Documentation](https://learn.microsoft.com/en-us/openapi/kiota/overview)

## License

This project is licensed under the MIT License.
