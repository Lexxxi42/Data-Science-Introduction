#!/bin/sh
tail -n +2 ../ex03/hh_positions.csv | cut -d',' -f2 | tr -d '"' | cut  -d'T' -f1 | while IFS= read -r line; do
    time="$line"
    head -n 1 ../ex03/hh_positions.csv > "$time.csv"
    tail -n +2 ../ex03/hh_positions.csv | grep $line >> "$time.csv"
done