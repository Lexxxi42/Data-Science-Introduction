#!/bin/sh
head -n 1 ../ex03/hh_positions.csv > concatenation.csv
cat *.csv | grep -v "has_test" | sort -t',' -k2,2 -k1 >> concatenation.csv