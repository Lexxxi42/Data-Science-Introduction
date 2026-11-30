#!/bin/bash

COUNT="20"

SEARCH=$(echo "$1" | jq -sRr "@uri")

if [ $# != 1 ]; then
    echo "Введите запрос в формате: ./hh.sh \"запрос\""
else
    curl -k -H 'User-Agent: api-test-agent' "https://api.hh.ru/vacancies?text=$SEARCH&search_field=name&per_page=$COUNT" | jq > hh.json
fi