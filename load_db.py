import sqlite3
import sys
from analyzer import parse_log

with open(sys.argv[1]) as f:
    line_no, summary, versions = parse_log(f)

conn = sqlite3.connect("results.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS failures")
cur.execute("DROP TABLE IF EXISTS devices")
cur.execute("CREATE TABLE devices (device INTEGER PRIMARY KEY, firmware TEXT)")
cur.execute("CREATE TABLE failures (device INTEGER, test TEXT, log_line INTEGER)")

for dev, fw in versions.items():
    cur.execute("INSERT INTO devices VALUES (?, ?)", (int(dev), fw))
for item in summary:
    cur.execute("INSERT INTO failures VALUES (?, ?, ?)",
                (int(item["device"]), item["test"], item["line"]))
    
conn.commit()
conn.close()