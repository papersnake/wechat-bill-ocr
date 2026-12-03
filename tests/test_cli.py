"""命令行集成测试：导出后自动打开 CSV 的行为。"""
from typer.testing import CliRunner

from wechat_bill import cli
from wechat_bill.config import Settings
from wechat_bill.models import BillRecord


def _patch_common(monkeypatch, tmp_path, opened):
    def fake_load(path=None):
        settings = Settings()
        settings.output.dir = str(tmp_path)
        return settings

    monkeypatch.setattr(cli.Settings, "load", fake_load)
    monkeypatch.setattr(
        cli, "collect_bills", lambda *args, **kwargs: [BillRecord(desc="测试", amount=-1.0)]
    )
    monkeypatch.setattr(cli, "open_file", lambda path: opened.append(path))


def test_cli_opens_generated_csv_by_default(monkeypatch, tmp_path):
    opened = []
    _patch_common(monkeypatch, tmp_path, opened)

    result = CliRunner().invoke(cli.app, ["--today"])

    assert result.exit_code == 0, result.output
    assert len(opened) == 1
    assert opened[0].suffix == ".csv"
    assert opened[0].exists()


def test_cli_no_open_skips_opening_csv(monkeypatch, tmp_path):
    opened = []
    _patch_common(monkeypatch, tmp_path, opened)

    result = CliRunner().invoke(cli.app, ["--today", "--no-open"])

    assert result.exit_code == 0, result.output
    assert opened == []
