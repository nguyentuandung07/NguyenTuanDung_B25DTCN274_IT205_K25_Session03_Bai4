while True:
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    new_staff_count = int(user_input)

    if new_staff_count <= 0:
        print("Số lượng phải là số nguyên lớn hơn 0. Vui lòng nhập lại.")
        continue

    print("Ghi nhận thành công")
    break
