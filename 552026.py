# Bài toán tính chỉ số BMI đơn giản
print("--- CHƯƠNG TRÌNH TÍNH BMI ---")

# Nhập dữ liệu từ bàn phím
can_nang = float(input("Nhập cân nặng của bạn (kg): "))
chieu_cao = float(input("Nhập chiều cao của bạn (m): "))

# Công thức tính BMI
bmi = can_nang / (chieu_cao ** 2)

# Xuất kết quả
print(f"Chỉ số BMI của bạn là: {bmi:.2f}")

# Đánh giá nhanh
if bmi < 18.5:
    print("Kết quả: Bạn hơi gầy một chút rồi!")
elif 18.5 <= bmi < 24.9:
    print("Kết quả: Tuyệt vời, bạn rất cân đối!")
else:
    print("Kết quả: Bạn nên tập thể dục nhiều hơn nhé!")
