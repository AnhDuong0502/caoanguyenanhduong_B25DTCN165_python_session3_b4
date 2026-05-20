while True:
    try:
        employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
        if employee_count > 0:
            print("Ghi nhận thành công")
            break
        else:
            print("Lỗi: Số lượng phải lớn hơn 0")
    except:
      print("Lỗi: Vui lòng nhập số nguyên hợp lệ")