import pytest
from httpx import AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_register_and_login_and_me():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # register
        r = await ac.post(
            "/auth/register",
            json={"username": "alice", "full_name": "Alice", "email": "a@example.com"},
            params={"password": "secret"},
        )
        assert r.status_code == 200, r.text
        # login
        r = await ac.post(
            "/auth/token",
            data={"username": "alice", "password": "secret"},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        assert r.status_code == 200, r.text
        token = r.json()["access_token"]
        # me
        r = await ac.get("/me", headers={"Authorization": f"Bearer {token}"})
        assert r.status_code == 200
        data = r.json()
        assert data["username"] == "alice"
        assert "hashed_password" not in data
