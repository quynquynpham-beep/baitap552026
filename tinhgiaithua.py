# Yêu cầu: Tính giai thừa n!
try:
    n = int(input("Nhập số nguyên n để tính giai thừa: "))
    if n < 0:
        print("Vui lòng nhập số không âm.")
    else:
        gt = 1
        for i in range(1, n + 1):
            gt *= i
        print(f"Giai thừa của {n} là: {gt}")
except ValueError:
    print("Lỗi: Bạn phải nhập một số nguyên!")
