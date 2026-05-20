# Nếu điều kiện if đúng -> chạy khối lệnh đó, bỏ qua toàn bộ elif và else phía dưới
# Nếu if sai -> kiểm tra elif tiếp theo
# Tiếp tục cho đến khi gặp điều kiện đúng đầu tiên

# Nguyên nhân lỗi : heart_rate > 100 đặt phía trên heart_rate > 120

print("-- EMERGENCY TRIAGE SYSTEM --")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
    
print("Triage process completed.")