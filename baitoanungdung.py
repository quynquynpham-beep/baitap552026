import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Cấu hình tên file (Đảm bảo file này nằm cùng thư mục với code)
file_name = 'financial_anomaly_data.csv'

if not os.path.exists(file_name):
    print(f"❌ LỖI: Không tìm thấy file '{file_name}'.")
    print("Mẹo: Hãy đảm bảo file dữ liệu đã giải nén và nằm chung thư mục với file code này.")
else:
    # 2. Đọc dữ liệu
    df = pd.read_csv(file_name)

    # 3. Kết quả thống kê mô tả (Dùng cho báo cáo Ý 2)
    print("\n" + "="*50)
    print("--- 1. KẾT QUẢ THỐNG KÊ MÔ TẢ BIẾN SỐ TIỀN ---")
    print(df['Amount'].describe())
    print("="*50)

    # 4. Thuật toán Isolation Forest
    # Bắt 1% các giao dịch có biến động lớn nhất (Spikes)
    model = IsolationForest(contamination=0.01, random_state=42)
    df['Is_Anomaly'] = model.fit_predict(df[['Amount']])

    # 5. Trích xuất danh sách bất thường (nhãn -1)
    anomalies = df[df['Is_Anomaly'] == -1].copy()
    print(f"\n--- 2. DANH SÁCH GIAO DỊCH BIẾN ĐỘNG BẤT THƯỜNG ---")
    print(f"Số lượng phát hiện: {len(anomalies)} giao dịch.")
    print(anomalies[['Timestamp', 'TransactionID', 'AccountID', 'Amount', 'Location']].head(10))

    # 6. Xuất file Excel kết quả
    try:
        output_name = 'ket_qua_bat_thuong_final.xlsx'
        anomalies.to_excel(output_name, index=False)
        print(f"\n✅ ĐÃ XUẤT FILE EXCEL: {output_name}")
    except:
        print("\n⚠️ Lưu ý: Cài openpyxl (pip install openpyxl) để xuất file Excel.")

    # 7. Vẽ biểu đồ biến động (Đã sửa lỗi mất lề phải)
    print("\n--- 3. ĐANG TẠO BIỂU ĐỒ BIẾN ĐỘNG... ---")
    
    # Tăng kích thước chiều ngang (20) để hiển thị hết 200.000 dòng dữ liệu
    plt.figure(figsize=(20, 8))

    # Vẽ đường biến động số tiền (Màu xanh nhạt)
    plt.plot(df.index, df['Amount'], color='dodgerblue', linewidth=0.5, alpha=0.3, label='Luồng biến động số tiền')

    # Chấm các điểm bất thường (Màu đỏ, ghim trên các đỉnh cao hoặc đáy)
    plt.scatter(anomalies.index, anomalies['Amount'], color='red', s=40, label='Điểm biến động bất thường', marker='o')

    # Trang trí biểu đồ
    plt.title("BIỂU ĐỒ TRỰC QUAN BIẾN ĐỘNG SỐ LƯỢNG TIỀN TRÊN SỔ CÁI", fontsize=18, fontweight='bold')
    plt.xlabel("Thứ tự giao dịch (Index)", fontsize=14)
    plt.ylabel("Số tiền (Amount)", fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.5)

    # Đưa chú thích (Legend) sang bên trái để không che khuất dữ liệu bên phải
    plt.legend(loc='upper left', fontsize=12)

    # TỰ ĐỘNG CĂN CHỈNH: Tránh mất lề phải, lề trái và tiêu đề
    plt.tight_layout()

    # Lưu ảnh chất lượng cao để chèn vào báo cáo
    plt.savefig('bieu_do_bien_dong_chuan.png', dpi=300, bbox_inches='tight')
    
    print("--- HOÀN THÀNH: Biểu đồ đã được lưu thành file 'bieu_do_bien_dong_chuan.png' ---")
    plt.show()
