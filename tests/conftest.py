from copy import deepcopy
from typing import AsyncIterator, Dict, Iterator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.main import MOCK_TASKS, app as fastapi_app
from app.models import DeveloperTask


@pytest.fixture
def app():
    return fastapi_app


@pytest_asyncio.fixture
async def client(app) -> AsyncIterator[AsyncClient]:
    transport = ASGITransport(app=app, raise_app_exceptions=False)
    async with AsyncClient(transport=transport, base_url="http://test") as async_client:
        yield async_client


@pytest.fixture
def db_session() -> None:
    return None


@pytest.fixture
def auth_token() -> str:
    return "test-token"


@pytest.fixture(autouse=True)
def reset_mock_tasks() -> Iterator[None]:
    original_tasks: Dict[int, DeveloperTask] = deepcopy(MOCK_TASKS)
    yield
    MOCK_TASKS.clear()
    MOCK_TASKS.update(original_tasks)
