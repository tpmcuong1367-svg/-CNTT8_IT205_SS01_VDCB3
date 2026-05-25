# Sử dụng hàm input() để nhận dữ liệu từ nhân viên lễ tân. Do tất cả dữ liệu cần thu thập đều là chuỗi ký tự (str), 
# chúng ta không cần phải ép kiểu (type casting) phức tạp như bài toán tính số thực, giúp giảm thiểu nguy cơ crash phần mềm.

# Sử dụng f-string kết hợp với các ký tự đặc biệt (*, -, |) để dựng khung "Phiếu khám bệnh điện tử" chuyên nghiệp, có cấu trúc rõ ràng.

print("=========================================================")
print("===   HỆ THỐNG SỐ HÓA - TIẾP NHẬN BỆNH NHÂN PHÒNG KHÁM   ===")
print("=========================================================\n")

ho_ten = input("1. Nhập họ và tên bệnh nhân: ")
ma_benh_an = input("2. Nhập mã bệnh án (Ví dụ: BN1024, BA9901): ")
khoa_kham = input("3. Nhập khoa/phòng khám chỉ định: ")

print("\n xử lý dữ liệu và xuất phiếu khám điện tử...\n")

print("*********************************************************")
print("* PHIẾU KHÁM BỆNH ĐIỆN TỬ                   *")
print("*********************************************************")
print(f"  - Mã bệnh án      : {ma_benh_an.upper()}")
print(f"  - Họ và tên       : {ho_ten.title()}")     
print(f"  - Khoa/Phòng khám : {khoa_kham}")
print("*********************************************************")
print("* STATUS: KHỞI TẠO THÀNH CÔNG - ĐÃ ĐỒNG BỘ LÊN HỆ THỐNG *")
print("*********************************************************\n")
print("👉 XÁC NHẬN: Quy trình số hóa hoàn tất. Có thể chuyển bệnh nhân sang phòng khám chuyên khoa.")