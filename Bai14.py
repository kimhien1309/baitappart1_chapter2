"""Bai14: : Viết một chương trình đọc hai số nguyên a và b từ người dùng. Chương trình sẽ tính toán và hiển thị:
Tổng của a và b
Hiệu của a và b
Tích của a và b
Thương của a chia cho b
Phần còn lại khi a được chia cho b
Kết quả của log_10a
Kết quả của ab
"""

import math

a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))
Sum = a + b
Sub = a - b
Mul = a * b
Div = a / b
Mod = a % b
Log = math.log10(a)
Pow = a ** b

print("Tổng của a và b là: ", Sum)
print("Hiệu của a và b là: ", Sub)
print("Tích của a và b là: ", Mul)
print("Thương của a chia cho b là: ", Div)
print("Phần còn lại khi a được chia cho b là: ", Mod)
print("Kết quả của log_10a là: ", Log)
print("Kết quả của ab là: ", Pow)
