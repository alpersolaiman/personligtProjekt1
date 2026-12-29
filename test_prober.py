import httpx

from prober import probe


def test_probe_reports_unreachable_site():
    succeeded, duration_ms, status_code, error = probe("https://finns-inte.invalid")

    assert succeeded is False
    assert duration_ms is None
    assert status_code is None
    assert error is not None


def test_probe_reports_server_error(monkeypatch):
    def fake_get(url, **kwargs):
        return httpx.Response(500)

    monkeypatch.setattr(httpx, "get", fake_get)

    succeeded, duration_ms, status_code, error = probe("https://example.com")

    assert succeeded is False
    assert duration_ms is not None
    assert 500 <= status_code <= 599
    assert error is None
