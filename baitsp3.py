print("===== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN =====")

patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_record = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám chỉ định: ")

print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print(
    "Bệnh nhân:",
    patient_name,
    "- Mã BA:",
    medical_record,
    "- Chuyển tới:",
    department
)

print("===== TIẾP NHẬN THÀNH CÔNG =====")