# Pytest fixtures for async FastAPI tests.
import os
import pytest
from dotenv import load_dotenv

load_dotenv('.env_33bf10ff-c6bc-4318-a3a1-aa48e353f40c', override=True)

from httpx import AsyncClient, ASGITransport
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from app.main import app
from app.database import Base, get_db
from app.core.security import get_password_hash
from app.models import *  # noqa: F401,F403

MAIN_DB_URL = os.getenv("DATABASE_URL", "")
_parts = MAIN_DB_URL.rsplit("/", 1)
TEST_DB_URL = (_parts[0] + "/" + _parts[1] + "_test") if len(_parts) == 2 else MAIN_DB_URL


@pytest.fixture(scope="session")
async def db_engine():
    main_engine = create_async_engine(MAIN_DB_URL, poolclass=NullPool)
    async with main_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await main_engine.dispose()

    engine = create_async_engine(TEST_DB_URL, poolclass=NullPool)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest.fixture
async def db_session(db_engine):
    factory = async_sessionmaker(db_engine, class_=AsyncSession, expire_on_commit=False)
    async with factory() as session:
        yield session
        await session.rollback()


@pytest.fixture(autouse=True)
async def seed_data(db_session):
    existing = await db_session.execute(select(User).where(User.email == "seed1@example.com"))
    if existing.scalar_one_or_none() is None:
        users = [
            User(
                email="seed1@example.com",
                full_name="Seed User 1",
                hashed_password=get_password_hash("password123"),
                is_active=True,
            ),
            User(
                email="seed2@example.com",
                full_name="Seed User 2",
                hashed_password=get_password_hash("password123"),
                is_active=True,
            ),
        ]
        db_session.add_all(users)
        await db_session.commit()


@pytest.fixture
async def client(db_session):
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()
