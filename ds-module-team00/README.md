# MovieLens Analytics (team project)

Analysis of the MovieLens dataset written as a small class hierarchy: films,
their genres and release years, users, and the ratings those users leave.

## Problem

The dataset is four related CSV files. Questions to answer: how ratings are
spread over years and over values, which films and users are most active, which
ones are rated highest, and which titles split the audience the most. Doing it
with plain functions would mean passing the same file paths and dictionaries
around; the project wraps each entity in a class instead.

## Contents

| Path | What it does |
|---|---|
| `src/movielens_analysis.py` | The classes |
| `src/movielens_report.ipynb` | Report: results, tables and conclusions |
| `src/ml-latest-small/` | `movies.csv`, `ratings.csv`, `tags.csv`, `links.csv` |

## Structure

`ProcessFile` — the base class: opens the file, parses rows, builds dictionaries
by a given field, sorts them, and computes mean, median and variance.

Inherited from it:

- `Ratings` — `dist_by_year`, `dist_by_rating`, `top_by_num_of_ratings`,
  `top_by_ratings`, `top_controversial`, `genres_variance`
- `Movies` — `dist_by_release`, `dist_by_genres`, `most_genres`
- `Users` — `users_rating`, `users_variance`, `users_controversial`,
  `users_top_genres`
- `Links` — matching the dataset ids with external sources

`top_controversial` is the interesting one: it ranks titles by rating variance,
so a film everyone loves and a film everyone argues about do not look the same.

## Skills

Inheritance and shared parsing in a base class, CSV processing, `collections`
(`Counter`, `defaultdict`), descriptive statistics, `pytest` tests, presenting
results in a notebook.
