order_list = ["GE001", "GE002", "GE003"]
while True:
    choice = input("""===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
===========================
Moi ban nhap lua chon (1-4): """)
    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sach don hang hien tai:")

                for i in range(1, len(order_list) + 1):
                    print(f"{i}. {order_list[i - 1]}")
        case "2":
            id = input("Moi nhap ma moi: ")
            new_id = id.strip().upper()
            order_list.append(new_id)
            print(f"Danh sach sau khi them moi la {order_list}")
        case "3":
            order_delele = input("Moi ban nhap don hang can xoa: ").strip().upper()
            if order_delele in order_list:
                order_list.remove(order_delele)
                print("Da xoa don hang thanh cong")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!!!")
        case "4":
            print("Thoat chuong trinh!!!")
            break
        case _:
            print("Lua chon khong hop le!!!")
