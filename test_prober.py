from prober import probe


def test_probe_reports_unreachable_site():
    succeeded, duration_ms, status_code, error = probe("https://finns-inte.invalid")

    assert succeeded is False
    assert duration_ms is None
    assert status_code is None
    assert error is not None