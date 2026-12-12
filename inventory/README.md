# Flix2You customer and inventory database

[Portfolio](../README.md) · [Schema](schema.sql) · [Sample records](sample.sql) · [Query](availability.sql) · [Run the demo](demo.py)

## How many copies are available right now?

For my Spring 2026 Flix2You project, I designed a relational database in Microsoft SQL Server to manage customers and inventory. I drew an entity-relationship diagram, normalized the tables, and wrote SQL scripts to create tables, update records, and query inventory.

This separate **SQLite demonstration** uses fictional titles and customer accounts. It runs in memory so you can try the idea without installing a database server.

## The tricky case

Copy 101 of *Last Over* was returned on March 3 and borrowed again on March 5. It has two loan records and still represents only one physical copy. A join that counts every loan would inflate the inventory total.

The query starts with titles, joins the physical copies, and includes only open loans in the second join. This keeps copies with no loan history in the results. A unique index prevents two open loans for the same copy.

```sql
LEFT JOIN loans AS l
    ON l.copy_id = c.copy_id AND l.returned_on IS NULL
```

| Title | Copies | On loan | Available |
| --- | ---: | ---: | ---: |
| Autumn Train | 2 | 1 | 1 |
| Blue Hour | 1 | 0 | 1 |
| Last Over | 3 | 1 | 2 |
| **Total** | **6** | **2** | **4** |

## How the records fit together

```mermaid
erDiagram
    TITLES ||--o{ COPIES : has
    COPIES ||--o{ LOANS : appears_in
    CUSTOMERS ||--o{ LOANS : borrows
```

A title can have several physical copies. Each loan belongs to one copy and one customer. A blank return date means the loan is open.

## Try it

From the repository folder, run `python inventory/demo.py`. The [tests](../tests/test_examples.py) also return copy 101 and borrow it again. Availability for *Last Over* goes from two to three and back to two. The history remains intact.

*AI-assisted demonstration with fictional records. The original academic project used Microsoft SQL Server.*
