import csv

with open("De1_NhanVien/dulieu/nhanvien.csv", "r") as file:
    reader = csv.DictReader(file)

    print("===== THONG TIN NHAN VIEN =====")

    for nv in reader:
        print("Ma NV:", nv["MaNV"])
        print("Ho ten:", nv["HoTen"])
        print("Phong ban:", nv["PhongBan"])
        print("Luong:", nv["Luong"])
        print("----------------------")
