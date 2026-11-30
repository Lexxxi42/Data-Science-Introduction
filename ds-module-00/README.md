# UNIX Command Line Tools

Data collection and preprocessing using only the command line: no Python, no
libraries, no IDE.

## What the project is about

The task was to build a small pipeline around the HeadHunter API and stay inside
shell utilities the whole way:

1. `curl` downloads the first 20 "data scientist" vacancies into a JSON file.
2. `jq` filters the needed fields and turns JSON into CSV.
3. `sort` orders the rows by creation date, then by id.
4. `sed` cleans position names — `"Senior Data Scientist"` becomes `"Senior"`,
   anything without a grade becomes `"-"`.
5. `uniq` counts how often each position occurs.
6. The result is split into files by date and glued back together, byte for byte.

## Contents

`src/` — currently empty. The shell scripts from this day were not preserved, so
only the description remains.

## Skills

`curl`, `jq`, `sort`, `uniq`, `sed`, `cat`, pipes and redirection, working with
JSON and CSV without a programming language.
