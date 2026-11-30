#!/bin/sh
head -n 1 ../ex02/hh_sorted.csv >  hh_positions.csv

tail -n +2 ../ex02/hh_sorted.csv | while IFS= read -r line; do
    MATCH_FOUND=""
    if echo "$line" | grep -qi 'Senior'; then
        MATCH_FOUND="Senior"
    fi

    if echo "$line" | grep -qi 'Middle'; then
        if [ -n "$MATCH_FOUND" ]; then
            MATCH_FOUND="$MATCH_FOUND/Middle"
        else
            MATCH_FOUND="Middle"
        fi
    fi

    if echo "$line" | grep -qi 'Junior'; then
        if [ -n "$MATCH_FOUND" ]; then
            MATCH_FOUND="$MATCH_FOUND/Junior"
        else
            MATCH_FOUND="Junior"
        fi
    fi

    if [ -z "$MATCH_FOUND" ]; then
        MATCH_FOUND="-"
    fi
    echo "$line" | awk -F',' -v pos="$MATCH_FOUND" 'BEGIN { OFS="," } { $3 = "\""pos"\""; print }' >> hh_positions.csv
done
tail -n +2 hh_positions.csv | sort -t',' -k2,2 -k1