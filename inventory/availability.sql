-- Restrict the join to open loans so a returned loan never inflates the count.
SELECT t.title,
       COUNT(c.copy_id) AS total,
       COUNT(l.loan_id) AS on_loan,
       COUNT(c.copy_id) - COUNT(l.loan_id) AS available
FROM titles AS t
LEFT JOIN copies AS c ON c.title_id = t.title_id
LEFT JOIN loans AS l ON l.copy_id = c.copy_id AND l.returned_on IS NULL
GROUP BY t.title_id, t.title
ORDER BY t.title;
