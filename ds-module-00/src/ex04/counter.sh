#!/bin/sh
echo "\"name\",\"count\"" > hh_uniq_positions.csv

Senior=$( grep -ci "Senior" ../ex02/hh_sorted.csv )
Middle=$( grep -ci "Middle" ../ex02/hh_sorted.csv )
Junior=$( grep -ci "Junior" ../ex02/hh_sorted.csv )

echo "\"Senior\",$Senior" >> hh_uniq_positions.csv
echo "\"Middle\",$Middle" >> hh_uniq_positions.csv
echo "\"Junior\",$Junior" >> hh_uniq_positions.csv