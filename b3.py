order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng")
    print("4. Thoát")

    choice = input("Nhập lựa chọn: ")

    # Hiển thị danh sách
    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng đang trống")

        else:
            print("Danh sách đơn hàng:")
            for i in range(len(order_list)):
                print(i + 1, ".", order_list[i])

    # Thêm đơn hàng
    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()
        order_list.append(new_order)
        print("Thêm thành công")

    elif choice == "3":
        delete_order = input("Nhập mã cần xóa: ")
        delete_order = delete_order.strip().upper()

        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Xóa thành công")

        else:
            print("Không tìm thấy đơn hàng")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")