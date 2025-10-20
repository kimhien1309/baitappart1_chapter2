"""Bài 16: Viết một chương trình xác định tốc độ di chuyển của một vật khi nó chạm đất. Người dùng sẽ nhập chiều cao mà từ đó vật đó được thả (đơn vị tính mét (m)).
Gợi ý: Sử dụng công thức v_f =√v_i^2 + 2ad  để tính tốc độ cuối cùng, v_i tốc độ ban đầu, a là gia tốc trọng trường, và d là độ cao. Tốc độ ban đầu của một vật là 0 m/s,  gia tốc trọng trường là 9,8 m/s2.
"""
import math

h = float(input("Nhập chiều cao h (m): "))

v_i = 0 # m/s
a = 9.8 # m/s^2

v_f = math.sqrt(v_i**2 + 2 * a * h)

print("Tốc độ di chuyển của vật khi chạm đất là: ", v_f, "m/s")
print(f"Tốc độ di chuyển của vật khi chạm đất là: {v_f:.2f} m/s")