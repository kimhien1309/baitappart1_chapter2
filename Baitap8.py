"""
 Viết chương trình tính diện tích tam giác đều theo định lý Heron. Yêu cầu nhập vào cạnh tam giác đều.

"""

import math

a = float (input("Nhập cạnh a: "))

S = (math.sqrt(3)/4) * a**2

print("Diện tích tam giác đều là: ", S)
