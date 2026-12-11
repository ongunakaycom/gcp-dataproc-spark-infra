"""Unit tests for scripts/check_plan_destroys.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.check_plan_destroys import build_summary, collect_destroys, main


def make_plan(*changes: dict) -> dict:
    return {"resource_changes": list(changes)}


def make_change(address: str, actions: list[str]) -> dict:
    return {"address": address, "change": {"actions": actions}}


def test_safe_plan_has_no_destroys() -> None:
    plan = make_plan(
        make_change("google_storage_bucket.staging", ["create"]),
        make_change("google_dataproc_cluster.example", ["update"]),
        make_change("google_project_service.required", ["no-op"]),
    )

    assert collect_destroys(plan) == []


def test_destroy_plan_is_reported() -> None:
    plan = make_plan(
        make_change("google_storage_bucket.staging", ["delete"]),
        make_change("google_dataproc_cluster.example", ["delete", "create"]),
    )

    destroys = collect_destroys(plan)

    assert destroys == [
        ("google_storage_bucket.staging", "delete"),
        ("google_dataproc_cluster.example", "delete → create"),
    ]


def test_missing_fields_are_tolerated() -> None:
    plan = {
        "resource_changes": [
            {},
            {"address": "google_project_iam_member.dataproc_worker"},
            {"address": "google_storage_bucket.staging", "change": {}},
        ]
    }

    assert collect_destroys(plan) == []


def test_plan_without_resource_changes_has_no_destroys() -> None:
    assert collect_destroys({}) == []


def test_build_summary_for_safe_plan() -> None:
    summary = build_summary([])

    assert "No resources would be destroyed" in summary
    assert "| Resource" not in summary


def test_build_summary_lists_destructive_resources() -> None:
    summary = build_summary(
        [("google_storage_bucket.staging", "delete → create")]
    )

    assert "**1 resource(s) would be destroyed.**" in summary
    assert "`google_storage_bucket.staging`" in summary
    assert "`delete → create`" in summary


def test_main_reports_safe_plan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    plan_path = tmp_path / "plan.json"
    plan_path.write_text(
        json.dumps(make_plan(make_change("google_storage_bucket.staging", ["create"]))),
        encoding="utf-8",
    )

    assert main(["check_plan_destroys.py", str(plan_path)]) == 0

    output = capsys.readouterr().out
    assert "No resources would be destroyed" in output


def test_main_warns_for_destructive_plan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    plan_path = tmp_path / "plan.json"
    plan_path.write_text(
        json.dumps(make_plan(make_change("google_storage_bucket.staging", ["delete"]))),
        encoding="utf-8",
    )

    assert main(["check_plan_destroys.py", str(plan_path)]) == 0

    output = capsys.readouterr().out
    assert "::warning::1 resource(s) would be destroyed" in output


def test_main_appends_summary_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    summary_path = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary_path))
    plan_path = tmp_path / "plan.json"
    plan_path.write_text(json.dumps(make_plan()), encoding="utf-8")

    assert main(["check_plan_destroys.py", str(plan_path)]) == 0

    assert "No resources would be destroyed" in summary_path.read_text(encoding="utf-8")


def test_main_handles_malformed_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    plan_path = tmp_path / "plan.json"
    plan_path.write_text("{not valid json", encoding="utf-8")

    assert main(["check_plan_destroys.py", str(plan_path)]) == 0

    output = capsys.readouterr().out
    assert "::warning::Could not read Terraform plan JSON" in output


def test_main_handles_missing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)

    assert main(["check_plan_destroys.py", str(tmp_path / "missing.json")]) == 0

    output = capsys.readouterr().out
    assert "::warning::Could not read Terraform plan JSON" in output
