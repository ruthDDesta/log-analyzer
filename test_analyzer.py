from analyzer import parse_log

def test_finds_one_failure():
    lines = [
        "2026-12-14 22:00:00 INFO  Device: #5 firmware=1.4.3 boot ok",
        "2026-12-14 22:01:00 ERROR Device: #5 ota update: CRC mismatch after download",
    ]
    line_no, summary, versions = parse_log(lines)
    assert line_no == 2
    assert len(summary) == 1
    assert summary[0]["device"] == "5"
    assert versions["5"] == "1.4.3"
    assert summary[0]["test"] == "ota update"

def test_empty_list():
    lines = []
    line_no, summary, versions = parse_log(lines)
    assert line_no == 0
    assert len(summary) == 0
    assert len(versions) == 0

def test_error_line_without_device_is_skipped():
    lines = [
        "2026-12-14 22:00:00 INFO  Device: #5 firmware=1.4.3 boot ok",
        "2026-12-14 22:01:00 ERROR powerup fail: no power detected",
    ]
    line_no, summary, versions = parse_log(lines)
    assert line_no == 2
    assert len(summary) == 0
    assert versions == {"5": "1.4.3"}

def test_finds_two_failures():
    lines = [
        "2026-12-14 22:00:00 INFO  Device: #16 firmware=1.4.3 boot ok",
        "2026-12-14 22:01:00 ERROR Device: #16 battery readout: ADC value out of range",
        "2026-12-14 22:00:00 INFO  Device: #8 firmware=1.4.2 boot ok",
        "2026-12-14 22:01:00 ERROR Device: #8 sleep current: measured 14.2 uA, limit 2.0 uA",
    ]
    line_no, summary, versions = parse_log(lines)
    assert line_no == 4
    assert len(summary) == 2
    assert summary[0]["device"] == "16"
    assert versions["16"] == "1.4.3"
    assert summary[0]["test"] == "battery readout"
    assert summary[0]["line"] == 2
    assert summary[1]["device"] == "8"
    assert versions["8"] == "1.4.2"
    assert summary[1]["test"] == "sleep current"
    assert summary[1]["line"] == 4

def test_warning_line():
    lines = [
        "2026-12-14 22:00:00 INFO  Device: #5 firmware=1.4.3 boot ok",
        "2026-12-14 22:01:00 WARN Device: #5 temperature: slightly higher than baseline",
    ]
    line_no, summary, versions = parse_log(lines)
    assert line_no == 2
    assert len(summary) == 10
    assert versions == {"5": "1.4.3"}