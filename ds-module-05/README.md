# Data Processing with pandas

A full pandas workflow on tabular data: load it, look at it, clean it, join it
with other tables, aggregate it — and then make it run faster.

## Contents

`src/data/` — the source tables:

- `auto.csv` — car characteristics and fuel consumption
- `owners.csv` — car owners
- `fines.csv` — traffic fines
- `surname.json` — surnames in JSON
- `feed-views.log` — a raw log of feed views

`src/` — six notebooks, each continuing the previous one:

| Notebook | What happens |
|---|---|
| `ex00/load_and_save` | Reading CSV, JSON and a log with `read_csv` / `read_json`; checking shape and dtypes |
| `ex01/basic_operations` | Selecting columns, rows and slices, boolean masks, `.loc` / `.iloc`, renaming |
| `ex02/preprocessing` | Missing values, duplicates, type casting, value counts per column |
| `ex03/selects_n_aggs` | Filtering with conditions, `groupby`, `agg`, counting and averaging |
| `ex04/enrichment` | Merging tables, adding a computed frame, comparing with the original |
| `ex05/optimizations` | Speed: the same transformation through a Python loop, `apply` and vectorised pandas, each measured with `%%timeit` (~210 ms for the loop) |

## Skills

`read_csv` / `read_json`, indexing and slicing, boolean filtering, missing data,
`groupby` and aggregation, `merge`, measuring speed instead of guessing.
