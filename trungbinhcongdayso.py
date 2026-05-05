# Yêu cầu: Tính trung bình cộng của dãy số
try:
    input_str = input("Nhập dãy số (cách nhau bằng dấu cách, ví dụ 5 10 15): ")
    # Chuyển chuỗi nhập vào thành danh sách số thực
    day_so = [float(x) for x in input_str.split()]
    
    if len(day_so) == 0:
        print("Dãy số rỗng!")
    else:
        trung_binh = sum(day_so) / len(day_so)
        print(f"Giá trị trung bình của dãy số là: {trung_binh}")
except ValueError:
    print("Lỗi: Dữ liệu nhập vào phải là các con số!")
