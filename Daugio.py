danh_sach_nhan_vien = []
current_id = 101

while True:
    print("\n========================================")
    print("      QUẢN LÝ NHÂN SỰ - STAFF MANAGER   ")
    print("========================================")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thống")
    print("4. Thoát chương trình")
    print("========================================")
    
    lua_chon = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if lua_chon == "1":
        print("\n--- THÊM NHÂN VIÊN MỚI ---")
        
        while True:
            name = input("Nhập tên nhân viên: ").strip()
            if name != "":
                break
            print("Lỗi: Tên nhân viên không được để trống. Vui lòng nhập lại!")
            
        while True:
            try:
                salary = float(input("Nhập mức lương: "))
                if salary > 0:
                    break
                else:
                    print("Lỗi: Mức lương phải là số dương (> 0). Vui lòng nhập lại!")
            except ValueError:
                print("Lỗi: Mức lương phải là một số thực hợp lệ. Vui lòng nhập lại!")
        
        nhan_vien_moi = {
            'id': current_id,
            'name': name,
            'salary': salary
        }
        danh_sach_nhan_vien.append(nhan_vien_moi)
        print(f"-> Thêm nhân viên thành công! ID: {current_id}")
        current_id += 1

    elif lua_chon == "2":
        print("\n--- DANH SÁCH NHÂN VIÊN ---")
        if not danh_sach_nhan_vien:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print(f"{'ID':<10} | {'TÊN NHÂN VIÊN':<20} | {'MỨC LƯƠNG':<10}")
            print("-" * 50)
            for nv in danh_sach_nhan_vien:
                print(f"{nv['id']:<10} | {nv['name']:<20} | {nv['salary']:<10}")

    elif lua_chon == "3":
        print("\n--- XÓA NHÂN VIÊN KHỎI HỆ THỐNG ---")
        try:
            id_xoa = int(input("Nhập ID nhân viên cần xóa: "))
        except ValueError:
            print("Lỗi: ID phải là một số nguyên!")
            continue
            
        nhan_vien_can_xoa = None
        for nv in danh_sach_nhan_vien:
            if nv['id'] == id_xoa:
                nhan_vien_can_xoa = nv
                break
        
        if nhan_vien_can_xoa:
            danh_sach_nhan_vien.remove(nhan_vien_can_xoa)
            print(f"-> Đã xóa nhân viên ID [{id_xoa}] thành công!")
        else:
            print("Không tìm thấy nhân viên để xóa!")

    elif lua_chon == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống Staff Manager. Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")