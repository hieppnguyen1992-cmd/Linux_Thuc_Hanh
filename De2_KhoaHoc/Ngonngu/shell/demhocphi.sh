#!/bin/bash
FILE="De2_KhoaHoc/data/khoahoc.csv"
awk -F',' 'NR>1 && $4>1000000 {dem++} END {print "So khoa hoc co hoc phi tren 1 trieu:", dem+0}' "$FILE"
