"""
Bài 10: Viết chương trình yêu cầu người dùng nhập chiều rộng và chiều dài của một căn phòng. Chiều dài và chiều rộng sẽ hiển thị kiểu số dấu phẩy động. Hiển thị diện tích căn phòng."""

import math 

a = float(input("Nhập chiều dài a: "))
b = float(input("Nhập chiều rộng b: "))

S = a * b
print("Diện tích căn phòng là: ", S , "m2")
print("Diện tích căn phòng là: ", round(S,2) , "m2")