# Hàm kiểm tra số nguyên tố tối ưu dùng 6n ± 1
import math


def is_prime(num):
    if num < 2:
        return False
    if num in (2, 3):
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False

    # chỉ cần duyệt đến sqrt(num)
    max_check = int(math.sqrt(num)) + 1
    for i in range(5, max_check, 6):
        if num % i == 0 or num % (i + 2) == 0:
            return False
    return True


# Hàm in tam giác số nguyên tố
def prime_triangle(n):
    count = 0     # đếm bao nhiêu số đã in
    current = 2   # bắt đầu từ số 2

    for row in range(1, n + 1):
        line = []
        while len(line) < row:
            if is_prime(current):
                line.append(current)
            current += 1
        print(" ".join(str(x) for x in line))


# --- Chương trình chính ---
n = int(input("Nhập số bậc của tam giác: "))
prime_triangle(n)


# clean code: dat ten bien, function mang y nghia ro rang.
# dry: nhung doan code giong nhau nen tach ra thanh tung function.
# kiss: viet code don gian, khong can phuc tap hay ngan gon.
