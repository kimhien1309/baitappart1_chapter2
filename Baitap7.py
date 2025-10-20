"""Viết chương trình tính diện tích tam giác theo công thức. Yêu cầu nhập vào 3 cạnh và các góc A,B và C (radian) """

import math 

a = float(input("Nhập cạnh a: "))
b = float(input("NHập cạnh b: "))
c = float(input("Nhập cạnh c: "))

A = float(input("Nhập góc A (radian): "))
B = float(input("Nhập góc B (radian): "))
C = float(input("Nhập góc C (radian): "))

S1 = 0.5 * a * b * math.sin(C)
S2 = 0.5 * b * c * math.sin(A)
S3 = 0.5 * c * a * math.sin(B)

print("Diện tích tam giác là: ", S1, S2, S3)