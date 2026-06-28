import os
import json
import httpx
import base64
from fastmcp import FastMCP


def create_server():
    # Use environment variables if present, otherwise default to local docker setup
    BAHMNI_URL = os.environ.get("BAHMNI_URL", "")
    USERNAME = os.environ.get("BAHMNI_USER", "")
    PASSWORD = os.environ.get("BAHMNI_PASSWORD", "")

    auth_string = f"{USERNAME}:{PASSWORD}"
    b64_auth = base64.b64encode(auth_string.encode("ascii")).decode("ascii")

    api_client = httpx.AsyncClient(
        base_url=BAHMNI_URL,
        headers={"Authorization": f"Basic {b64_auth}"},
        verify=False,
        timeout=30.0,
    )

    # Use robust relative file path resolution for direct execution
    current_dir = os.path.dirname(os.path.abspath(__file__))
    spec_path = os.path.join(current_dir, "openapi.json")

    with open(spec_path, "r") as f:
        openapi_spec = json.load(f)

    return FastMCP.from_openapi(
        name="Bahmni API Server",
        openapi_spec=openapi_spec,
        client=api_client,
    )


def main():
    mcp = create_server()
    mcp.run()


if __name__ == "__main__":
    main()