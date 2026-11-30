# Environments, Web Scraping, Profiling and Testing

A module about the tooling around a script rather than the script itself: how to
keep dependencies in order, pull data from a website, find out where a parser
wastes time, and lock its behaviour with tests.

## Contents

| Path | What it does |
|---|---|
| `ex00/test.py` | Checks whether a virtual environment is active and prints its path |
| `ex01/pies_bars.sh`, `data.dat` | One-line shell script drawing a bar chart from `data.dat` with `termgraph` |
| `ex02/librarian.py` | Collects installed packages into `requirements.txt` and archives the environment into a zip |
| `ex03/financial.py` | Scrapes an income statement page (`requests` + `BeautifulSoup`), validates the URL, extracts one field by ticker |
| `ex04/financial_enhanced.py` | Same parser with caching and cleaner structure |
| `ex04/profiling-*.txt` | `cProfile` output sorted by `ncalls`, `tottime`, `cumtime`, plus an HTTP-delay and a `sleep` experiment |
| `ex05/financial_test.py` | `pytest` tests for the parser: return type, ticker handling, known values |

## What the profiling shows

The reports compare sorting keys and reveal that most wall time is spent waiting
on the network, not in Python — the reason caching was added in
`financial_enhanced.py`.

## Skills

`venv` and dependency management, `requests`, `BeautifulSoup`, regex validation
of responses, `cProfile` and `pstats`, `pytest`, separating logic so it can be
tested.
