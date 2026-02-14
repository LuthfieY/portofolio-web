import pytest
import httpx
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


@pytest.mark.asyncio
async def test_login_endpoint_sets_httponly_cookie_on_valid_credentials():
    login_url = f"{BASE_URL}/api/auth/login"
    valid_data = {
        "username": os.getenv("ADMIN_USER"),
        "password": os.getenv("ADMIN_PASS")
    }
    invalid_data = {
        "username": os.getenv("ADMIN_USER"),
        "password": "wrongpassword"
    }

    async with httpx.AsyncClient(timeout=30) as client:
        # Test valid credentials
        response = await client.post(login_url, data=valid_data)
        assert response.status_code == 200
        json_resp = response.json()
        assert "message" in json_resp
        assert "username" in json_resp
        # Verify HttpOnly cookie is set
        cookies = response.headers.get_list("set-cookie")
        assert any("access_token" in c for c in cookies), "access_token cookie not set"
        assert any("httponly" in c.lower() for c in cookies), "Cookie missing HttpOnly flag"

        # Test invalid credentials
        response_invalid = await client.post(login_url, data=invalid_data)
        assert response_invalid.status_code == 401