import pytest
from httpx import AsyncClient
from typing import Optional
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
USERNAME = os.getenv("ADMIN_USER")
PASSWORD = os.getenv("ADMIN_PASS")
LOGIN_URL = f"{BASE_URL}/api/auth/login"
PROJECT_URL = f"{BASE_URL}/api/project/"

@pytest.mark.asyncio
async def test_delete_project_requires_authentication():
    async with AsyncClient(timeout=30) as client:

        # Helper function to login and get JWT token
        async def get_token() -> Optional[str]:
            data = {"username": USERNAME, "password": PASSWORD}
            resp = await client.post(LOGIN_URL, data=data)
            if resp.status_code == 200:
                json_resp = resp.json()
                return json_resp.get("access_token") or json_resp.get("token") or json_resp.get("jwt") or json_resp.get("accessToken")
            return None

        # Helper function to create a project for testing delete
        async def create_project(token: str) -> Optional[str]:
            # Use minimal multipart data for create project (title, description, image)
            # Image is required: send a tiny fake image binary
            multipart = {
                "title": (None, "Test Project for Deletion"),
                "description": (None, "Temporary project to test deletion."),
                "image": ("test.png", b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", "image/png"),
            }
            headers = {"Authorization": f"Bearer {token}"}
            resp = await client.post(PROJECT_URL, files=multipart, headers=headers)
            if resp.status_code == 200:
                json_resp = resp.json()
                return json_resp.get("id") or json_resp.get("_id") or json_resp.get("project_id")
            return None

        token = await get_token()
        assert token is not None, "Login failed, cannot get auth token."

        # Scenario 1: Deleting a project succeeds with valid authentication
        project_id = await create_project(token)
        assert project_id is not None, "Failed to create project needed for deletion test."

        headers_auth = {"Authorization": f"Bearer {token}"}
        try:
            delete_resp = await client.delete(f"{PROJECT_URL}{project_id}", headers=headers_auth)
            assert delete_resp.status_code == 200
            delete_json = delete_resp.json()
            # Expect deleted project confirmation or message key
            assert isinstance(delete_json, dict)
        finally:
            # Attempt to cleanup in case delete failed
            await client.delete(f"{PROJECT_URL}{project_id}", headers=headers_auth)

        # Scenario 2: Deleting a non-existent project returns 404
        non_existent_id = "000000000000000000000000"  # Dummy ObjectId-like string
        delete_resp_404 = await client.delete(f"{PROJECT_URL}{non_existent_id}", headers=headers_auth)
        assert delete_resp_404.status_code == 404

        # Scenario 3: Deleting a project without authentication returns 401
        # First create another project to delete without auth
        project_id_2 = await create_project(token)
        assert project_id_2 is not None, "Failed to create second project needed for unauthorized delete test."

        try:
            delete_resp_unauth = await client.delete(f"{PROJECT_URL}{project_id_2}")
            assert delete_resp_unauth.status_code == 401
        finally:
            # Cleanup by deleting with auth
            await client.delete(f"{PROJECT_URL}{project_id_2}", headers=headers_auth)
