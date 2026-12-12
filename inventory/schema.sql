-- SQLite teaching example. All titles, accounts and transactions are fictional.
PRAGMA foreign_keys = ON;

CREATE TABLE titles (
    title_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL UNIQUE
);

CREATE TABLE copies (
    copy_id INTEGER PRIMARY KEY,
    title_id INTEGER NOT NULL REFERENCES titles(title_id)
);

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    account_label TEXT NOT NULL UNIQUE
);

CREATE TABLE loans (
    loan_id INTEGER PRIMARY KEY,
    copy_id INTEGER NOT NULL REFERENCES copies(copy_id),
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    checked_out TEXT NOT NULL,
    returned_on TEXT,
    CHECK (returned_on IS NULL OR returned_on >= checked_out)
);

-- A copy can have many past loans, but only one open loan at a time.
CREATE UNIQUE INDEX one_open_loan_per_copy
    ON loans(copy_id) WHERE returned_on IS NULL;
