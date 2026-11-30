# Data Science Track

My solutions to the Data Science bootcamp modules. Every module lives in its own
folder together with a `README.md` (English) and a `README_RUS.md` (Russian)
describing what the project is about and what happens inside.

## Modules

| Folder | Topic | Stack | Status |
|---|---|---|---|
| [`ds-module-00`](ds-module-00/) | UNIX command line tools | shell, curl, jq, sed | no solution |
| [`ds-module-01`](ds-module-01/) | Python: syntax and semantics | Python | done |
| [`ds-module-02`](ds-module-02/) | Python: object-oriented programming | Python, OOP | done |
| [`ds-module-03`](ds-module-03/) | Environments, scraping, profiling and tests | requests, BeautifulSoup, cProfile, pytest | done |
| [`ds-module-04`](ds-module-04/) | Iterators, generators and performance | Python | done |
| [`ds-module-05`](ds-module-05/) | Data processing with pandas | pandas, NumPy | done |
| [`ds-module-06`](ds-module-06/) | SQL for data analysis | SQLite, SQL | done |
| [`ds-module-07`](ds-module-07/) | Data visualization | matplotlib, seaborn, plotly | done |
| [`ds-module-08`](ds-module-08/) | Intro to machine learning | scikit-learn, pandas | done |
| [`ds-module-09`](ds-module-09/) | Advanced machine learning | scikit-learn | done |
| [`ds-module-team00`](ds-module-team00/) | MovieLens analytics, team project | Python, OOP, pytest | done |

[`ds-module-00`](ds-module-00/) has no solution: the folder contains only the
description of the project.

## Layout

Two layouts coexist, they follow the order in which the modules were written:

- **`src/`** — modules 00, 01, 03, 05, 06, 07, 08, 09 and the team project. Code and
  data sit next to each other: `src/exNN/` holds the exercises, `src/data/` holds
  the datasets. In `ds-module-08` and `ds-module-09` some datasets lie directly in
  `src/`.
- **`exNN/` directly under the module folder** — modules 02 and 04.

## Datasets

The data files (`csv`, `json`, `log`, `sqlite`) are tracked on purpose: the
notebooks depend on them and the projects should be reproducible after a clone.
Generated artefacts — `__pycache__`, `.ipynb_checkpoints`, virtual environments —
are excluded by the root `.gitignore`.

## Stack

Python, Jupyter, pandas, NumPy, scikit-learn, matplotlib, seaborn, plotly, SQL
(SQLite), Git.
