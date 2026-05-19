full_name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Tuổi: "))
spo2_level = int(input("Nồng độ oxy trong máu (SpO2): "))
heart_rate = int(input("Nhịp tim (nhịp/phút): "))
bhyt = input("Có thẻ BHYT không (yes/no): ")

if full_name == "":
    print("Không được để trống họ tên")
else:
    if spo2_level < 90 or heart_rate > 120:
        triage = "ĐỎ (Cấp cứu khẩn)"
    else:
        if (spo2_level >= 90 and spo2_level <= 95) or (heart_rate >= 100 and heart_rate <= 120):
            triage = "VÀNG (Theo dõi sát)"
        else:
            triage = "XANH (Khám thường)"

    if age < 6 or age >= 80:
        fee = 0
    else:
        if bhyt == "yes":
            fee = 250000
        else:
            fee = 500000

    print("----- KẾT QUẢ PHÂN LOẠI -----")
    print("Tình trạng:", triage)
    print("Viện phí tạm ứng:", fee)