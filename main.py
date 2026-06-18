from .functions.view_menu import view_menu
from .functions.add_drink import add_new_drink
from .functions.toggle_status import update_status
from .drink import Drink

# Dữ liệu mẫu
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                view_menu(menu)
            case "2":
                add_new_drink(menu)
            case "3":
                update_status(menu)
            case "4":
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1-4.")


if __name__ == "__main__":
    main()