print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')

name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')


# code lỗi đề bài
print('Tên bệnh nhân:', symptom)
print('Tuổi:', name_patient)
print('Triệu chứng:', age)
# lỗi ở đây, đã nhập sai biến khi in ra thông tin bệnh nhân, 
# tên lại là symptom, tuổi lại là name_patient, triệu chứng lại là age, dẫn đến in ra thông tin sai lệch.


# Sửa lỗi in ra thông tin bệnh nhân đúng với biến đã nhập
print(' -- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)

