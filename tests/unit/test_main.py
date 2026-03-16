from typing import List

import pytest

from app.main import fetch_all_tasks, generate_productivity_report
from app.models import DeveloperTask, ProductivityReport, TaskStatus


@pytest.mark.asyncio
async def test_fetch_all_tasks_returns_developer_tasks() -> None:
    tasks = await fetch_all_tasks()

    assert isinstance(tasks, list)
    assert all(isinstance(task, DeveloperTask) for task in tasks)


@pytest.mark.asyncio
async def test_generate_productivity_report_calculates_completion_metrics() -> None:
    report = await generate_productivity_report()

    assert isinstance(report, ProductivityReport)
    assert report.total_tasks == 3
    assert report.completed_tasks == 1
    assert report.total_hours_spent == 23.5
    assert report.completion_rate == 0.33


@pytest.mark.asyncio
async def test_generate_productivity_report_handles_empty_tasks(monkeypatch: pytest.MonkeyPatch) -> None:
    async def fake_fetch_all_tasks() -> List[DeveloperTask]:
        return []

    monkeypatch.setattr("app.main.fetch_all_tasks", fake_fetch_all_tasks)

    report = await generate_productivity_report()

    assert report.total_tasks == 0
    assert report.completed_tasks == 0
    assert report.total_hours_spent == 0
    assert report.completion_rate == 0.0
