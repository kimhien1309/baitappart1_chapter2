"""
Bài 9: Chạy chương trình Bài 7, nhập giá trị cho trường hợp tam giác đều (lưu ý: giá trị cạnh tam giác = giá trị cạnh tam giác Bài 8). Đánh giá kết quả khi chạy chương trình Bài 7 và Bài 8

"""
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