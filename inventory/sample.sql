INSERT INTO titles (title_id, title) VALUES
    (1, 'Last Over'), (2, 'Autumn Train'), (3, 'Blue Hour');

INSERT INTO copies (copy_id, title_id) VALUES
    (101, 1), (102, 1), (103, 1), (201, 2), (202, 2), (301, 3);

INSERT INTO customers (customer_id, account_label) VALUES
    (1, 'Demo 01'), (2, 'Demo 02'), (3, 'Demo 03');

-- Copy 101 went out again after being returned. Copy 301 has never gone out.
INSERT INTO loans (loan_id, copy_id, customer_id, checked_out, returned_on) VALUES
    (1, 101, 1, '2026-03-01', '2026-03-03'),
    (2, 101, 2, '2026-03-05', NULL),
    (3, 102, 3, '2026-03-02', '2026-03-04'),
    (4, 201, 1, '2026-03-06', NULL);
