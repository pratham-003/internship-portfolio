"""Run the fictional inventory example in a temporary in-memory database."""

import sqlite3
from contextlib import closing
from pathlib import Path


def sql(filename):
    return Path(__file__).with_name(filename).read_text(encoding="utf-8")


def populate(db):
    db.executescript(sql("schema.sql"))
    db.executescript(sql("sample.sql"))


def availability(db):
    return db.execute(sql("availability.sql")).fetchall()


def main():
    with closing(sqlite3.connect(":memory:")) as db:
        populate(db)
        print("Title             Total    On loan    Available")
        for title, total, on_loan, available in availability(db):
            print(f"{title:<16} {total:>6} {on_loan:>10} {available:>12}")


if __name__ == "__main__":
    main()
