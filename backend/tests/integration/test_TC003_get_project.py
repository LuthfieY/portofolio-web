import pytest
import httpx
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
AUTH_USERNAME = os.getenv("ADMIN_USER")
AUTH_PASSWORD = os.getenv("ADMIN_PASS")

@pytest.mark.asyncio
async def test_get_project_by_id_returns_project_or_404():
    async with httpx.AsyncClient(timeout=30) as client:
        # First, get list of projects to obtain a valid ID (public endpoint, no auth)
        list_resp = await client.get(f"{BASE_URL}/api/project/")
        assert list_resp.status_code == 200
        projects = list_resp.json()
        assert isinstance(projects, list)

        if projects:
            valid_id = projects[0].get("id") or projects[0].get("_id") or projects[0].get("ID") or projects[0].get("Id")
            assert valid_id, "Valid project ID not found in response"

            # Test valid ID returns project object
            get_resp = await client.get(f"{BASE_URL}/api/project/{valid_id}")
            assert get_resp.status_code == 200
            project = get_resp.json()
            assert isinstance(project, dict)
            # Validate that returned project ID matches
            returned_id = project.get("id") or project.get("_id") or project.get("ID") or project.get("Id")
            assert returned_id == valid_id
        else:
            # No projects to test, skip valid ID test
            pytest.skip("No projects available to test valid project ID retrieval")

        # Test invalid ID returns 404
        invalid_id = "nonexistentid1234567890"
        resp_404 = await client.get(f"{BASE_URL}/api/project/{invalid_id}")
        assert resp_404.status_code == 404