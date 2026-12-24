#!/bin/bash

FILE="De1_NhanVien/dulieu/nhanvien.csv"

awk -F',' 'NR>1 {
    tong = $3 + $4
    printf "Nhan vien: %s | Tong thu nhap: %.0f VND\n", $1, tong
}' "$FILE"
