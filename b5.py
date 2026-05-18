patient_name = input("Nhập họ tên : ")
patient_id = input("Nhập mã bệnh nhân : ")
body_temperature = float(input("Nhập nhiệt độ cơ thể : "))
heart_rate = int(input("Nhập nhịp tim : "))
body_weight = float(input("Nhập cân nặng : "))


print(f"Họ và tên: {patient_name}")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Nhiệt độ: {body_temperature} độ C")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Cân nặng: {body_weight} kg")


print(f"patient_name: {type(patient_name)}")
print(f"patient_id: {type(patient_id)}")
print(f"body_temperature: {type(body_temperature)}")
print(f"heart_rate: {type(heart_rate)}")
print(f"body_weight: {type(body_weight)}")