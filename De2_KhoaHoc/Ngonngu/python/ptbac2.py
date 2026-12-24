import math

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))

delta = b**2 - 4*a*c

if a == 0:
    print("Day khong phai phuong trinh bac 2")
elif delta < 0:
    print("Phuong trinh vo nghiem")
elif delta == 0:
    print("Nghiem kep:", -b/(2*a))
else:
    x1 = (-b + math.sqrt(delta))/(2*a)
    x2 = (-b - math.sqrt(delta))/(2*a)
    print("Hai nghiem:", x1, "va", x2)
