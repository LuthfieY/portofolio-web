import httpx
import pytest
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
LOGIN_URL = f"{BASE_URL}/api/auth/login"
SYNC_ALL_URL = f"{BASE_URL}/api/project/sync-all"
USERNAME = os.getenv("ADMIN_USER")
PASSWORD = os.getenv("ADMIN_PASS")
TIMEOUT = 30.0


async def get_auth_token(client: httpx.AsyncClient) -> str:
    response = await client.post(
        LOGIN_URL,
        data={"username": USERNAME, "password": PASSWORD},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    json_data = response.json()
    assert "access_token" in json_data and json_data["access_token"], "No access token returned"
    return json_data["access_token"]


@pytest.mark.asyncio
async def test_sync_all_projects_requires_authentication():
    async with httpx.AsyncClient() as client:
        # Attempt sync without authentication - expect 401
        response = await client.post(SYNC_ALL_URL, timeout=TIMEOUT)
        assert response.status_code == 401

        # Login to get JWT token
        token = await get_auth_token(client)
        headers = {"Authorization": f"Bearer {token}"}

        # Attempt sync with valid authentication - expect 200 and count in response
        response = await client.post(SYNC_ALL_URL, headers=headers, timeout=TIMEOUT)
        assert response.status_code == 200
        json_data = response.json()
        assert "count" in json_data and isinstance(json_data["count"], int) and json_data["count"] >= 0



