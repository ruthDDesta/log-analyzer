.headers on
.mode column

-- All failures
SELECT * FROM failures;

-- OTA failures only
SELECT * FROM failures WHERE test = 'ota update';

-- Failures sorted by device
SELECT * FROM failures ORDER BY device;

-- Failures per test, most first
SELECT test, COUNT(*) AS total FROM failures GROUP BY test ORDER BY total DESC;

-- Devices per firmware version
SELECT firmware, COUNT(*) AS total FROM devices GROUP BY firmware;

-- Devices with more than one failure
SELECT device, COUNT(*) AS total FROM failures GROUP BY device HAVING COUNT(*) > 1;

-- Each failure with its device's firmware version
SELECT failures.test, devices.firmware FROM failures JOIN devices ON failures.device = devices.device;

-- OTA failures per firmware version
SELECT failures.test, devices.firmware, COUNT(*) AS total FROM failures JOIN devices ON failures.device = devices.device WHERE failures.test = 'ota update' GROUP BY devices.firmware, failures.test;

-- OTA failing devices vs total devices per firmware version
SELECT devices.firmware, COUNT(DISTINCT devices.device) AS total, COUNT(DISTINCT failures.device) AS fails FROM devices LEFT JOIN failures ON failures.device = devices.device AND failures.test = 'ota update' GROUP BY devices.firmware;

-- OTA failure rate per firmware version (LEFT JOIN keeps devices with no failures)
SELECT devices.firmware, COUNT(DISTINCT devices.device) AS total, COUNT(DISTINCT failures.device) AS fails, ROUND(100.0 * COUNT(DISTINCT failures.device) / COUNT(DISTINCT devices.device)) AS fail_pct FROM devices LEFT JOIN failures ON failures.device = devices.device AND failures.test = 'ota update' GROUP BY devices.firmware;