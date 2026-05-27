# Hàm input trong python dùng để nhập dữ liệu từ bàn phím 
# dữ liệu nhập là số nhưng được lưu dưới dạng chuỗi tại vì không được ép kiểu dữ liệu nên mặc định sẽ là kiểu chuỗi
# sửa code
print("--- Hệ thống nhập chỉ số sinh tồn ---")
name_patiend = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng: "))
print("Bệnh nhân: ",name_patiend)
print("cân nặng: ",weight)
print("Cảnh báo - kiểu dữ liệu đang lưu là: ",type(weight))