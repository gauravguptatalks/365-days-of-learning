"""Text and time.

Joining, cleaning and formatting text, then bytes and timezones.
"""

import sqlite3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo  # on Windows, first run: pip install tzdata


# --- Why is += in a loop a problem? ---
# Strings cannot change, so each += can copy all the old text again.
# Collect the pieces in a list and join them once.

rows = []
for number in range(1, 4):
    rows.append(f"row {number}")
print(" | ".join(rows))  # row 1 | row 2 | row 3


# --- strip() vs removeprefix() ---
# strip() removes any of these letters from both ends.
# removeprefix() and removesuffix() remove that exact text, once.

file_name = "cab_bill.csv"
print(file_name.strip("abc"))  # _bill.csv
print(file_name.removeprefix("cab_"))  # bill.csv
print(file_name.removesuffix(".csv"))  # cab_bill


# --- When should you use f-strings? ---
# Use them for readable text.

item, price = "masala dosa", 1234.5
print(f"{item.title()} costs Rs {price:,.2f}")  # Masala Dosa costs Rs 1,234.50
print(f"{price=}")  # price=1234.5

# Never use them for SQL. A bad user can change your query.
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT)")
db.execute("INSERT INTO users VALUES ('asha'), ('ravi')")

typed = "x' OR '1'='1"

unsafe = f"SELECT name FROM users WHERE name = '{typed}'"
print(db.execute(unsafe).fetchall())  # [('asha',), ('ravi',)]

safe = "SELECT name FROM users WHERE name = ?"
print(db.execute(safe, (typed,)).fetchall())  # []

db.close()


# --- str vs bytes ---
# str is text for people. bytes is raw data for files and networks.

text = "चाय"
data = text.encode("utf-8")
print(len(text))  # 3
print(len(data))  # 9
print(data.decode("utf-8") == text)  # True


# --- Why use a timezone-aware datetime? ---
# Without a timezone, nobody knows which moment you mean.
# Store the time in UTC and convert it only when you show it.

utc = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)
print(utc.astimezone(ZoneInfo("Asia/Kolkata")))  # 2027-01-01 17:30:00+05:30
print(utc.astimezone(ZoneInfo("America/New_York")))  # 2027-01-01 07:00:00-05:00
