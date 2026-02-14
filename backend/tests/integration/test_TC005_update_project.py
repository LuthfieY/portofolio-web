import pytest
from httpx import AsyncClient
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
USERNAME = os.getenv("ADMIN_USER")
PASSWORD = os.getenv("ADMIN_PASS")

@pytest.mark.asyncio
async def test_update_existing_project_requires_authentication():
    async with AsyncClient(base_url=BASE_URL, timeout=30) as client:
        # Login to get JWT token
        login_data = {"username": USERNAME, "password": PASSWORD}
        login_response = await client.post("/api/auth/login", data=login_data)
        assert login_response.status_code == 200
        token = login_response.json().get("access_token")
        assert token and isinstance(token, str)

        headers_auth = {"Authorization": f"Bearer {token}"}

        # Step 1: Create a new project to update later (multipart/form-data with required fields and a dummy image)
        import io

        dummy_image_content = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00"
        files = {
            "title": (None, "Test Project Update"),
            "description": (None, "Description for update test"),
            "image": ("test.png", io.BytesIO(dummy_image_content), "image/png"),
        }
        create_response = await client.post(
            "/api/project/", files=files, headers=headers_auth
        )
        assert create_response.status_code == 200
        project_created = create_response.json()
        project_id = project_created.get("id")
        assert project_id and isinstance(project_id, str)

        try:
            # Step 2: Successful update with valid auth and existing project id
            update_payload = {
                "title": "Updated Project Title",
                "description": "Updated description",
                # Other fields can optionally be included here if the API accepts JSON PUT body
            }
            update_response = await client.put(
                f"/api/project/{project_id}",
                data=update_payload,
                headers=headers_auth,
            )
            assert update_response.status_code == 200
            updated_project = update_response.json()
            assert updated_project.get("title") == "Updated Project Title"
            assert updated_project.get("description") == "Updated description"

            # Step 3: 404 for non-existent project id with auth
            non_existent_id = "000000000000000000000000"
            response_404 = await client.put(
                f"/api/project/{non_existent_id}",
                json=update_payload,
                headers=headers_auth,
            )
            assert response_404.status_code == 404

            # Step 4: 401 Unauthorized when no auth provided
            response_401 = await client.put(
                f"/api/project/{project_id}",
                json=update_payload,
            )
            assert response_401.status_code == 401

        finally:
            # Cleanup: delete the created project
            await client.delete(f"/api/project/{project_id}", headers=headers_auth)


