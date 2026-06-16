# Seed initial database records.
import asyncio

from dotenv import load_dotenv

load_dotenv('.env_33bf10ff-c6bc-4318-a3a1-aa48e353f40c', override=True)

from sqlalchemy import select
from app.core.security import get_password_hash
from app.database import AsyncSessionLocal, engine, Base
from app.models import User


async def seed() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all, checkfirst=True)

    async with AsyncSessionLocal() as session:
        result = await session.execute(select(User))
        existing = result.scalars().all()
        if existing:
            return

        users = [
            User(
                email="alice@example.com",
                full_name="Alice Example",
                hashed_password=get_password_hash("password123"),
                is_active=True,
            ),
            User(
                email="bob@example.com",
                full_name="Bob Example",
                hashed_password=get_password_hash("password123"),
                is_active=True,
            ),
            User(
                email="carol@example.com",
                full_name="Carol Example",
                hashed_password=get_password_hash("password123"),
                is_active=True,
            ),
        ]
        session.add_all(users)
        await session.commit()

        count_result = await session.execute(select(User))
        _ = len(count_result.scalars().all())


if __name__ == "__main__":
    asyncio.run(seed())
