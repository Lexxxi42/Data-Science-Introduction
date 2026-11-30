# UNIX Command Line Tools

Data collection and preprocessing with the command line only: no Python, no
libraries, no IDE. The task was to take a live response from the HeadHunter API
and carry it all the way to a cleaned, deduplicated and partitioned CSV.

## Contents

| Path | What it does |
|---|---|
| `ex00/hh.sh` | Takes a search query, URL-encodes it with `jq -sRr "@uri"`, asks the HeadHunter API for the first 20 vacancies and saves the answer to `hh.json`; a wrong number of arguments prints a hint instead of calling the API |
| `ex00/hh.json` | The raw API response: 286 vacancies found, 20 requested |
| `ex01/filter.jq` | Keeps five fields — `id`, `created_at`, `name`, `has_test`, `alternate_url` — and renders them with `@csv` |
| `ex01/json_to_csv.sh` | Applies the filter to `../ex00/hh.json` and writes `hh.csv`: a header plus 20 rows |
| `ex02/sorter.sh` | Copies the header with `head`, then sorts the rest by `created_at` and, for equal dates, by `id` |
| `ex02/hh_sorted.csv` | The same 20 rows, ordered by date |
| `ex03/cleaner.sh` | Keeps only `Senior`, `Middle` and `Junior` in the name column, joins several grades with `/` and puts `-` when there is none; the field is rewritten with `awk` |
| `ex03/hh_positions.csv` | 20 rows reduced to a grade or to `-`: 10 vacancies have no grade at all, one carries all three |
| `ex04/counter.sh` | Counts how many times each grade is mentioned in the sorted table with `grep -ci` and writes three rows to `hh_uniq_positions.csv`, so a row with several grades is counted for each of them |
| `ex04/hh_uniq_positions.csv` | `Senior 1`, `Middle 2`, `Junior 9` |
| `ex05/partitioner.sh` | Cuts the date out of `created_at` and writes one file per date — eight days in this sample — each with the header and that day's rows |
| `ex05/concatenator.sh` | Glues the parts back together, drops the repeated headers and sorts the result again into `concatenation.csv`, which matches `hh_positions.csv` |

## Skills

`curl`, `jq` (`@uri`, `@csv`, filters kept in a separate file), `sort` with
several keys, `grep`, `awk` field assignment, `cut` and `tr`, `IFS` loops,
redirection, and handling the header row with `head` and `tail`.
