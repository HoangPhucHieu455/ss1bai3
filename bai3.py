# dữ liệu đầu vào gồm : tên bệnh nhân mã bênhj nhân ,khoa /phòng khám chỉ định
#kiểu dữ liệu : tên bệnh nhân str 
#mã bệnh nhân str 
# phòng khám chỉ định :str

# bắt y tá nhập đầy đủ thông tin của bệnh nhân sau dố in ra phiếu khám bệnh 

name_patient =input ("Nhập vảo tên bệnh nhân : ")
code_patient =input ("Nhập vào mã bệnh nhân : ")
department =input("Nhập vào khoa chỉ định : ")
clinic = input ("Phòng khám chỉ định :  ")

print ("___PHIÊU KHÁM BỆNH ___")
print(f" Tên bệnh nhân : {name_patient}")
print(f"Mã bệnh nhân : {code_patient}")
print(f"Chuyển tới : {department}/{clinic}")