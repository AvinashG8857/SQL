# all_in_one_sql_examples.py
# Run this file directly: python all_in_one_sql_examples.py
# It creates a sample SQLite database and demonstrates common SQL queries with examples.

import sqlite3
from pprint import pprint

DB_NAME = 'sql_learning.db'


def run_query(cursor, title, query, params=None, fetch=True):
    print('\n' + '=' * 90)
    print(title)
    print('-' * 90)
    print(query.strip())
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    if fetch:
        rows = cursor.fetchall()
        pprint(rows)


def main():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    setup_sql = """
DROP TABLE IF EXISTS employee_projects;
DROP TABLE IF EXISTS projects;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL,
    location TEXT NOT NULL
);

CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    dept_id INTEGER,
    salary REAL,
    hire_date TEXT,
    email TEXT UNIQUE,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);

CREATE TABLE projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT NOT NULL,
    budget REAL NOT NULL
);

CREATE TABLE employee_projects (
    emp_id INTEGER,
    project_id INTEGER,
    role TEXT,
    PRIMARY KEY (emp_id, project_id),
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);
"""
    cur.executescript(setup_sql)

    cur.executemany(
        'INSERT INTO departments VALUES (?, ?, ?);',
        [
            (1, 'IT', 'Pune'),
            (2, 'HR', 'Mumbai'),
            (3, 'Finance', 'Bengaluru'),
            (4, 'QA', 'Pune')
        ]
    )

    cur.executemany(
        'INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?);',
        [
            (1, 'Avinash', 1, 75000, '2025-01-15', 'avinash@example.com'),
            (2, 'Priya', 2, 62000, '2024-06-01', 'priya@example.com'),
            (3, 'Rahul', 1, 88000, '2023-03-12', 'rahul@example.com'),
            (4, 'Sneha', 4, 70000, '2025-02-10', 'sneha@example.com'),
            (5, 'Kiran', 3, 95000, '2022-11-25', 'kiran@example.com'),
            (6, 'Amit', None, 54000, '2026-01-01', 'amit@example.com')
        ]
    )

    cur.executemany(
        'INSERT INTO projects VALUES (?, ?, ?);',
        [
            (101, 'ERP Upgrade', 500000),
            (102, 'QA Automation', 180000),
            (103, 'AI Analytics', 750000)
        ]
    )

    cur.executemany(
        'INSERT INTO employee_projects VALUES (?, ?, ?);',
        [
            (1, 101, 'Developer'),
            (1, 103, 'Analyst'),
            (3, 103, 'Lead Developer'),
            (4, 102, 'QA Engineer'),
            (5, 101, 'Finance Coordinator')
        ]
    )

    conn.commit()

    queries = [
        ('1. SELECT all rows', 'SELECT * FROM employees;'),
        ('2. SELECT specific columns', 'SELECT name, salary FROM employees;'),
        ('3. DISTINCT values', 'SELECT DISTINCT dept_id FROM employees;'),
        ('4. WHERE condition', 'SELECT * FROM employees WHERE salary > 70000;'),
        ('5. AND condition', 'SELECT * FROM employees WHERE dept_id = 1 AND salary > 80000;'),
        ('6. OR condition', 'SELECT * FROM employees WHERE dept_id = 2 OR dept_id = 4;'),
        ('7. BETWEEN', 'SELECT * FROM employees WHERE salary BETWEEN 60000 AND 80000;'),
        ('8. LIKE', "SELECT * FROM employees WHERE name LIKE 'A%';"),
        ('9. IN', 'SELECT * FROM employees WHERE dept_id IN (1, 4);'),
        ('10. IS NULL', 'SELECT * FROM employees WHERE dept_id IS NULL;'),
        ('11. ORDER BY ASC', 'SELECT name, salary FROM employees ORDER BY salary ASC;'),
        ('12. ORDER BY DESC', 'SELECT name, salary FROM employees ORDER BY salary DESC;'),
        ('13. LIMIT', 'SELECT * FROM employees LIMIT 3;'),
        ('14. COUNT', 'SELECT COUNT(*) AS total_employees FROM employees;'),
        ('15. SUM', 'SELECT SUM(salary) AS total_salary FROM employees;'),
        ('16. AVG', 'SELECT AVG(salary) AS avg_salary FROM employees;'),
        ('17. MIN and MAX', 'SELECT MIN(salary), MAX(salary) FROM employees;'),
        ('18. GROUP BY', 'SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;'),
        ('19. HAVING', 'SELECT dept_id, AVG(salary) FROM employees GROUP BY dept_id HAVING AVG(salary) > 70000;'),
        ('20. INNER JOIN', 'SELECT e.name, d.dept_name FROM employees e INNER JOIN departments d ON e.dept_id = d.dept_id;'),
        ('21. LEFT JOIN', 'SELECT e.name, d.dept_name FROM employees e LEFT JOIN departments d ON e.dept_id = d.dept_id;'),
        ('22. CROSS JOIN', 'SELECT e.name, p.project_name FROM employees e CROSS JOIN projects p LIMIT 5;'),
        ('23. Subquery AVG', 'SELECT name FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);'),
        ('24. Subquery IN', "SELECT name FROM employees WHERE dept_id IN (SELECT dept_id FROM departments WHERE location = 'Pune');"),
        ('25. EXISTS', 'SELECT name FROM employees e WHERE EXISTS (SELECT 1 FROM employee_projects ep WHERE ep.emp_id = e.emp_id);'),
        ('26. Alias', 'SELECT name AS employee_name, salary AS monthly_salary FROM employees;'),
        ('27. CASE', """SELECT name, salary,
            CASE
                WHEN salary >= 90000 THEN 'High'
                WHEN salary >= 70000 THEN 'Medium'
                ELSE 'Low'
            END AS salary_band
            FROM employees;"""),
        ('28. CREATE INDEX', 'CREATE INDEX IF NOT EXISTS idx_employee_salary ON employees(salary);'),
        ('29. UPDATE', 'UPDATE employees SET salary = 80000 WHERE emp_id = 1;'),
        ('30. Verify UPDATE', 'SELECT emp_id, name, salary FROM employees WHERE emp_id = 1;'),
        ('31. DELETE', 'DELETE FROM employee_projects WHERE emp_id = 5 AND project_id = 101;'),
        ('32. Verify DELETE', 'SELECT * FROM employee_projects;')
    ]

    for title, query in queries:
        fetch = query.strip().upper().startswith('SELECT')
        run_query(cur, title, query, fetch=fetch)
        if not fetch:
            conn.commit()
            print('Query executed successfully.')

    print('\n' + '=' * 90)
    print('EXTRA SQL SCRIPTS YOU SHOULD KNOW')
    print('-' * 90)

    extras = {
        'CREATE VIEW': """CREATE VIEW emp_dept_view AS
SELECT e.name, d.dept_name, e.salary
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;""",

        'VIEW USAGE': 'SELECT * FROM emp_dept_view;',

        'TRANSACTION': """BEGIN TRANSACTION;
UPDATE employees SET salary = salary + 5000 WHERE dept_id = 4;
COMMIT;""",

        'ROLLBACK': """BEGIN TRANSACTION;
DELETE FROM employees WHERE emp_id = 6;
ROLLBACK;""",

        'UNION': """SELECT name FROM employees WHERE dept_id = 1
UNION
SELECT name FROM employees WHERE dept_id = 4;"""
    }

    for k, v in extras.items():
        print(f'\n{k}:\n{v}')

    conn.close()


if __name__ == '__main__':
    main()