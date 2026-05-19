patient_name = input("Nhập tên bệnh nhân: ")
patient_dob = int(input("Nhập năm sinh bệnh nhân: "))
sick_days = int(input("Nhập ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể: "))
price = float(input("Nhập giá khám: "))
result = None
type_of_examination = None

while not bool(patient_name.strip()) or len(patient_name) > 150:
    patient_name = input("Nhập lại tên bệnh nhân:")

while patient_dob < 1900 or patient_dob > 2500:
    print("Age out of range")
    patient_dob = int(input("Nhập lại tuổi bệnh nhân:"))

while sick_days < 0 or sick_days > 100:
    print("sick day out of range")
    sick_days = int(input("Nhập lại ngày bị bệnh: "))

while body_temperature < 30 or body_temperature > 45:
    print("temperature out of range")
    body_temperature = float(input("Nhập lại nhiệt độ cơ thể: "))

while price < 0:
    print("price out of range")
    price = float(input("Nhập lại giá: "))

print(f"Tuổi bệnh nhân: {2026 - patient_dob}")
price = price * 1.1

if body_temperature > 38 and sick_days > 3:
    result = "Nguy hiểm"
elif body_temperature > 38:
    result = "Sốt cao"
elif body_temperature > 37.5:
    result = "Sốt nhẹ"
else:
    result = "Bình thường"

if result == "Nguy hiểm":
    if 2026 - patient_dob > 60:
        type_of_examination = "Cấp cứu"
    else:
        type_of_examination = "Ưu tiên cao"
else:
    type_of_examination = "Bình thường"

print("\n\nKết quả")
print("Tên",patient_name)
print("Tuổi",2026 - patient_dob > 60)
print("Nhiệt độ", body_temperature)
print("Số ngày bệnh", sick_days)
print("Tình trạng",result)
print("Mức độ ưu tiên", type_of_examination)
print("Tổng chi phí",price)
print("Mức chi phí", "Cao" if price > 500000 else "Thấp")