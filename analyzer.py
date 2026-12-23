import sys
import re
from collections import Counter

summary = []
versions = {}
fail_version = {}

with open(sys.argv[1]) as file:
    for line_no, line in enumerate(file, start=1):
        if "ERROR" in line:
            match = re.search(r"Device: #(\d+) (.+?):", line)
            #print(line)
            #print(match.group(1))
            #print(match.group(2))
            if match:
                summary.append({"device": match.group(1), "test": match.group(2), "line": line_no})

        if "boot ok" in line:
            match2 = re.search(r"Device: #(\d+) firmware=([0-9.]+)",line)
            if match2:
                versions[match2.group(1)] = match2.group(2)

print ("Number of lines in file:", line_no)
print("Number of failures: ", len(summary))
print("Failures by test: ")
tests = Counter(item["test"] for item in summary)
for tst, count in tests.items():
    print(f"  {tst}: {count}")
print("Devices with more than one failure:")
devices = Counter(item["device"] for item in summary)
for dvc, count in devices.items():
    if count > 1:
        print(f"  #{dvc}: {count}")
print("Devices per firmware version")
fws = Counter(versions.values())
for fw, count in fws.items():
    print(f"  {fw}: {count}")
print("Devices per failed version:")
for item in summary:
    if item["test"] == "ota update":
        fail_version[item["device"]] = versions[item["device"]]
fails = Counter(fail_version.values())
for fls, count in fails.items():
    print(f"  {fls}: {count}")

print("OTA failure rate by firmware version:")
for fw, total in fws.items():
    failed = fails[fw]
    print(f"  {fw}: {failed} of {total} ({failed/total*100:.0f}%)")
