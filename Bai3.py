raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))

    if choice == 1:
        print("\n=== Dữ Liệu Gốc Ban Đầu ===")
        print(raw_data)
    elif choice == 2:
        raw_data = raw_data.strip()
        employees = raw_data.split(" | ")

        for emp in employees:
            info = emp.split(";")
            
            emp_id = info[0].strip().upper()      
            name = info[1].strip().title()         
            phone = info[2].strip()              
            department = info[3].strip().upper()

            print()
            print("Mã Nhân Viên: ", emp_id)
            print("Họ và Tên: ", name)
            print("Số Điên Thoại: ", phone)
            print("Phòng Ban: ", department)
    elif choice == 3:
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

        flag = False

        raw_data = raw_data.strip()
        employees = raw_data.split(" | ")

        for emp in employees:
            if search_id in emp.upper():
                info = emp.split(";")
                
                emp_id = info[0].strip().upper()      
                name = info[1].strip().title()         
                phone = info[2].strip()              
                department = info[3].strip().upper()

                print()
                print("Mã Nhân Viên: ", emp_id)
                print("Họ và Tên: ", name)
                print("Số Điên Thoại: ", phone)
                print("Phòng Ban: ", department)
                flag = True
                break
        if flag == False:
            print("Nhập lại ID cần tìm!")
    elif choice == 4:
        print("Thoát chương trình!")
        break
    else:
        print("\nNhập lại lựa chọn của bạn!")
