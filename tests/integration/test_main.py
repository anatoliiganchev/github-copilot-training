import pytest
from httpx import AsyncClient

from app.models import DeveloperTask, ProductivityReport


@pytest.mark.asyncio
@pytest.mark.integration
async def test_status_returns_ok(client: AsyncClient) -> None:
    response = await client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
@pytest.mark.integration
async def test_tasks_returns_200_and_valid_models(client: AsyncClient) -> None:
    response = await client.get("/tasks")

    assert response.status_code == 200
    payload = response.json()
    tasks = [DeveloperTask.model_validate(item) for item in payload]
    assert len(tasks) >= 1


@pytest.mark.asyncio
@pytest.mark.integration
async def test_report_returns_200_and_valid_model(client: AsyncClient) -> None:
    response = await client.get("/report")

    assert response.status_code == 200
    report = ProductivityReport.model_validate(response.json())
    assert report.total_tasks >= 0


@pytest.mark.asyncio
@pytest.mark.integration
async def test_log_task_returns_created_task(client: AsyncClient) -> None:
    response = await client.post(
        "/log_task",
        json={"task_id": 999, "title": "Document API", "status": "pending", "hours_spent": 1.5},
    )

    assert response.status_code == 200
    created_task = DeveloperTask.model_validate(response.json())
    assert created_task.task_id == 4
    assert created_task.title == "Document API"


@pytest.mark.asyncio
@pytest.mark.integration
async def test_log_task_validation_error_on_missing_title(client: AsyncClient) -> None:
    response = await client.post(
        "/log_task",
        json={"task_id": 999, "status": "pending", "hours_spent": 1.5},
    )

    assert response.status_code == 422


@pytest.mark.asyncio
@pytest.mark.integration
async def test_tasks_returns_500_when_fetch_fails(
    client: AsyncClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def failing_fetch_all_tasks():
        raise RuntimeError("backend unavailable")

    monkeypatch.setattr("app.main.fetch_all_tasks", failing_fetch_all_tasks)

    response = await client.get("/tasks")

    assert response.status_code == 500
