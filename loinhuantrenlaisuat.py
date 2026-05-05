# Yêu cầu: Tính lợi nhuận sau 12 tháng
try:
    goc = float(input("Nhập số tiền ban đầu (VNĐ): "))
    lai_suat_phan_tram = float(input("Nhập lãi suất năm (ví dụ nhập 6 cho 6%): "))
    
    # Chuyển phần trăm sang số thập phân (6% -> 0.06)
    lai_suat_thap_phan = lai_suat_phan_tram / 100
    
    loi_nhuan = goc * lai_suat_thap_phan
    tong_tien = goc + loi_nhuan
    
    print("-" * 30)
    print(f"Lợi nhuận sau 12 tháng: {loi_nhuan:,.0f} VNĐ")
    print(f"Tổng số tiền nhận được: {tong_tien:,.0f} VNĐ")
except ValueError:
    print("Lỗi: Vui lòng nhập số tiền và lãi suất bằng số!")