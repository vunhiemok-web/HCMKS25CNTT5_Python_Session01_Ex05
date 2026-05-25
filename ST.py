
print("=================================================")
print("     KIOSK TỰ PHỤC VỤ - BỆNH VIỆN SỨC KHỎE VÀNG")
print("=================================================")
print("Xin chào Quý bệnh nhân!")
print("Vui lòng nhập thông tin theo hướng dẫn bên dưới.")
print("Ví dụ nhập đúng sẽ được hiển thị trong từng câu hỏi.")
print("=================================================\n")

# Tên biến          | Nội dung                     | Kiểu dữ liệu 
# patient_id        | Mã bệnh nhân                 | str           
# patient_name      | Họ và tên bệnh nhân          | str           
# patient_age       | Tuổi                         | int           
# body_temperature  | Nhiệt độ cơ thể              | float         
# heart_rate        | Nhịp tim                     | int           
# body_weight       | Cân nặng                     | float         
#

# 1. Chào đón bệnh nhân
# 2. Thu thập dữ liệu từ bàn phím
# 3. Ép kiểu dữ liệu về đúng chuẩn
# 4. Hiển thị Phiếu khám bệnh điện tử
# 5. Hiển thị Log hệ thống cho IT kiểm tra

patient_id = input(
    "Nhập mã bệnh nhân (Ví dụ: BN999): "
)

patient_name = input(
    "Nhập họ và tên bệnh nhân (Ví dụ: Nguyen Van A): "
)

patient_age = input(
    "Nhập tuổi bệnh nhân bằng số nguyên "
    "(Ví dụ: 25): "
)

body_temperature = input(
    "Nhập nhiệt độ cơ thể theo đơn vị độ C "
    "(Ví dụ đúng: 37.5): "
)

heart_rate = input(
    "Nhập nhịp tim theo BPM "
    "(Ví dụ đúng: 85): "
)

body_weight = input(
    "Nhập cân nặng theo kg "
    "(Ví dụ đúng: 60.5): "
)

patient_age = int(patient_age)

body_temperature = float(body_temperature)

heart_rate = int(heart_rate)

body_weight = float(body_weight)

print("\n")
print("=================================================")
print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("=================================================")

print(f"Mã bệnh nhân      : {patient_id}")
print(f"Họ tên bệnh nhân  : {patient_name}")
print(f"Tuổi              : {patient_age}")
print(f"Nhiệt độ cơ thể   : {body_temperature} °C")
print(f"Nhịp tim          : {heart_rate} BPM")
print(f"Cân nặng          : {body_weight} kg")

print("=================================================")
print("Khai báo hoàn tất. Vui lòng chờ gọi số thứ tự.")
print("=================================================")

print("\n")
print("=================================================")
print("               SYSTEM LOG")
print("=================================================")

print("patient_id       =", type(patient_id))
print("patient_name     =", type(patient_name))
print("patient_age      =", type(patient_age))
print("body_temperature =", type(body_temperature))
print("heart_rate       =", type(heart_rate))
print("body_weight      =", type(body_weight))

print("=================================================")
