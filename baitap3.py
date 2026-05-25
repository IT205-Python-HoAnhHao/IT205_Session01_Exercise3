# input dữ liệu vào: 
# họ vs tên bệnh nhân (kiểu chuổi), mã bệnh nhân (kiểu chuổi), khoa/phòng khám chỉ định (kiểu chuỗi)
# output dữ liệu ra: 
# in ra màn hình phiếu khám bệnh điện tử:
# Bệnh nhân: [Họ tên]- Mã BA: [Mã bệnh án] - chuyển tới: [Khoa/Phòng khám ]
# các bước thực hiện: 
#b1: dùng lệnh input để người dùng nhập dữ liệu 3 thông tin: Tên, Mã bệnh án, Phòng khám
# b2: lưu 3 thông tin đó vào biến 
# b3: dùng lệnh print để in ra kết quả bằng cách nói chuổi lại với nhau


full_name = input("Nhập tên bệnh nhân: ")
id_medical_record = input("Nhập mã bệnh án:")
clinic = input("Nhập khoa/phòng khám chỉ định: ")

print("Bệnh nhân: ",full_name   ,"Mã BA: ",id_medical_record    ,"Chuyển tới: ",clinic)