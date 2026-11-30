# SQL for Data Analysis

Queries against `checking-logs.sqlite` — a database of students' activity in the
learning platform — from a first `SELECT` to an A/B test comparison.

## Contents

`src/data/checking-logs.sqlite` — the database: page views, commits, deadlines,
student identifiers.

| Notebook | What it does |
|---|---|
| `ex00/ex00_first_select` | Connects to SQLite from Python, reads the table schema, first `SELECT` with `WHERE` |
| `ex01/ex01_subquery` | Nested queries: filtering by an aggregate computed in a subquery |
| `ex02/ex02_joins` | `JOIN`s between views and commits, aligning two tables by student and date |
| `ex03/ex03_aggs` | `GROUP BY` with `COUNT`, `AVG`, `MIN`/`MAX`, ordering the result |
| `ex04/ex04_ab-test` | The A/B test itself |

## The A/B test

Two groups of students — the test one got access to a new platform, the control
one did not — and two states: before and after the introduction. The analysis
compares how the gap between a commit and the deadline changed in each group, so
the effect of the platform can be separated from the general trend.

## Skills

`sqlite3` from Python, `SELECT` / `WHERE` / `ORDER BY`, subqueries, `JOIN`,
`GROUP BY` and aggregates, framing an A/B test and reading its result.
