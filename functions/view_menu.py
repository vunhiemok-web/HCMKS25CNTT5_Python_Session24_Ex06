def view_menu(menu):
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print("Mã món | Tên món          | Giá bán | Trạng thái")
    print("-" * 55)
    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code:<6} | {drink.name:<16} | {drink.price:<7} | {status}")