#  Hệ thống quản lý nhân sự (Staff Manager)


print ("==========================================")

print (" QUẢN LÝ NHÂN SỰ -STAFF MANAGER")
print ("==========================================")

while True :
    print ("=====================================")
    print ("1. Thêm nhân viên mới" )
    print ("2. Danh sách nhân viên")
    print ("3. Xóa nhân viên khỏi hệ thống")
    print ("4. Thoát chương trình")
    
    print ("=============================================")
    
    choice = input("Nhập lưa chọn của bạn từ (1-4): ").strip()
    
    
    # Chức năng 1 : Thêm nhân viên mới 
    
 # Id tự động tăng dần bắt đầu từ 101 mỗi nhân viên 
    employee_id =101
    print ("Mã nhân viên tự động :",employee_id)
    # Tên nhân viên không được bỏ trống 
    name = input("Tên nhân viên : ").strip()
    if name == "":
        print (" Tên nhân viên không được bỏ trống .")
        continue 


    Salary = input("Nhập mức lương của nhân viên : ")
    print ("Lương của nhân viên : ",Salary)
    
    if Salary > 0:
        print ("Lương nhân viên hợp lệ")
    else:
        print ("Lương nhân viên khôn hợp lệ")
    
# 2 . Hiển thị danh sách nhân viên 
#  Nếu List rỗng , thông báo : "chưa có dữ liệu nhân sự"
# Nếu có dữ liệu , trình bày dưới dạng bảng 
if Employee < 0 :
    print ("[Thông báo ]: Chưa có dữ liệu nhân sự ")
else :
    print (f"{ID : < 5} | {"Tên nhân viên : <10"} | {"Mức lương : <15"}")
print ("--------------------------------------------------------------")



# Chức năng 3 : Xóa nhân viên 

# Nếu tìm thấy thì xóa khỏi List và in ra thông báo : "Đã báo nhân viên ID [id] thành công !" 
# Nếu không tồn tại : Thông báo "Không tìm thấy nhân viên để xóa "
  
if Employee :
    print ("Không tìm thấy nhân viên cần xóa trong danh sách yêu cầu ")
else :
    Employee.pop(101)
    print("Đã xóa thành công nhân viên ra khỏi danh sách ")

elif choice =="4":
    print ("Kết thúc chương trình . Hẹn gặp lại")
    
else : 
    print ("Lưa chọn của bạn không hợp lệ . Vui lòng nhập lại nhé ")
    

