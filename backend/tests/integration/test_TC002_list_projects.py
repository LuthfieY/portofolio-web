import pytest
from httpx import AsyncClient
import os


BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


@pytest.mark.asyncio
async def test_list_all_projects_returns_array_of_projects():
    async with AsyncClient(base_url=BASE_URL, timeout=30.0) as client:
        response = await client.get("/api/project/")
    assert response.status_code == 200
    json_data = response.json()
    assert isinstance(json_data, list)
    # Each item in list should be a dict (project object)
    for project in json_data:
        assert isinstance(project, dict)