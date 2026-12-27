# Test Log Analyzer

A Python tool that reads nightly device test logs and summarizes the failures.

## What it does
- Counts failures and groups them by the kinds of tests done
- Flags devices that failed more than once
- Compares OTA update failure rates across firmware versions

## Files
- `analyzer.py`: the log analyzer
- `test_analyzer.py`: pytest tests
- `ota_failures.sh`: a Bash version of the OTA failure check
- `sample_nightly.log`: synthetic sample data

## Usage
    python3 analyzer.py sample_nightly.log

## Example output
```
Devices per firmware version
  1.4.2: 27
  1.4.3: 13
OTA failures per failed version:
  1.4.2: 1
  1.4.3: 6
OTA failure rate by firmware version:
  1.4.2: 1 of 27 (4%)
  1.4.3: 6 of 13 (46%)
```

## Running the tests
    pytest

## About the sample log
`sample_nightly.log` is synthetic data I used for practice, in the same format
as the logs the tool expects (Device / Test / Status lines).

## What I learned
- Used Linux command-line tools (grep, pipes, sort, uniq) and a Bash script to explore
  test logs and find failure patterns.
- Used Python and regular expressions to parse logs into structured data and summarize
  failures by test, device and firmware version.
- Wrote pytest tests covering normal logs, an empty log, malformed lines and warnings.
- Used Git to track the project as I built it.

## Next steps
- Return a non-zero exit code when failures are found, so a nightly run can flag itself.
- Query the failures with SQL.
