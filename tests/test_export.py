"""导出与自动打开 CSV 的测试。"""
from wechat_bill import export


def test_open_file_uses_system_default_program(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(export.sys, "platform", "win32", raising=False)
    monkeypatch.setattr(export.os, "startfile", lambda p: calls.append(p), raising=False)

    path = tmp_path / "bills.csv"
    path.write_text("描述,金额\n", encoding="utf-8-sig")

    assert export.open_file(path) is True
    assert calls == [str(path)]


def test_open_file_failure_is_reported_not_raised(monkeypatch, tmp_path):
    monkeypatch.setattr(export.sys, "platform", "linux", raising=False)

    def boom(*args, **kwargs):
        raise FileNotFoundError("xdg-open")

    monkeypatch.setattr(export.subprocess, "run", boom)

    assert export.open_file(tmp_path / "bills.csv") is False
