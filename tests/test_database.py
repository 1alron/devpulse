import pytest
from sqlalchemy import text

from devpulse.db.session import engine


@pytest.mark.anyio
async def test_database_connection() -> None:
    try:
        async with engine.connect() as connection:
            result = await connection.execute(text("SELECT 1"))

        assert result.scalar_one() == 1
    finally:
        await engine.dispose()
