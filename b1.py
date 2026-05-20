# Biến total_budget đang bị đặt bên trong for nên mỗi lần lặp tổng tiền bị reset về 0

print(" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")

# Khởi tạo chiếc hộp dựng tổng tiền
total_budget = 0

# Vòng Lặp chạy 3 Lần để nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xu ly nhan vien so", employee_number)
    # Nhập mức Lương
    salary = int(input (" Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng don tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")