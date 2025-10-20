"""
 Bai11: Viết chương trình đọc chiều dài và chiều rộng của một cánh đồng từ người dùng. Hiển thị diện tích của cánh đồng theo theo đơn vị tính là Mẫu Anh. Gợi ý: Một Mẫu Anh bằng 43.560 met vuông.

"""

import math

a = float(input("Nhập chiều dài a: "))
b = float(input("Nhập chiều rộng b: "))

S = a * b
S_mau_anh = S / 43560

print("Diện tích cánh đồng là: ", S_mau_anh , "Mẫu Anh")
print("Diện tích cánh đồng là: ", round(S_mau_anh,2) , "Mẫu Anh")
