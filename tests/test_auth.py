# Auth endpoint tests.
import pytest
from uuid import uuid4

from tests.utils.factories import user_create_payload, user_login_payload


@pytest.mark.asyncio
async def test_register(client):
    payload = user_create_payload(email=f"{uuid4()}@example.com")
    response = await client.post("/api/v1/auth/register", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]


@pytest.mark.asyncio
async def test_login_valid(client):
    payload = user_create_payload(email=f"{uuid4()}@example.com")
    await client.post("/api/v1/auth/register", json=payload)

    response = await client.post("/api/v1/auth/login", json=user_login_payload(email=payload["email"]))
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data


@pytest.mark.asyncio
async def test_me(client):
    payload = user_create_payload(email=f"{uuid4()}@example.com")
    await client.post("/api/v1/auth/register", json=payload)
    login = await client.post("/api/v1/auth/login", json=user_login_payload(email=payload["email"]))
    token = login.json()["access_token"]

    response = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == payload["email"]


@pytest.mark.asyncio
async def test_invalid_token(client):
    response = await client.get(
        "/api/v1/auth/me", headers={"Authorization": "Bearer invalid"}
    )
    assert response.status_code == 401
