#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

mkdir -p dist

for i in {1..4}; do
    day=$(printf "day_%02d" "$i")
    files=("$day"/"$day"_*.pdf)

    if [[ ${#files[@]} -ne 1 ]]; then
        echo "Expected exactly one lecture PDF in $day"
        exit 1
    fi

    cp "${files[0]}" "dist/day${i}.pdf"
done
