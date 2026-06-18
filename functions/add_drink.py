from ..drink import Drink, is_valid_price
from .utils import find_drink

def add_new_drink(menu):
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")
    code = input("Nhập mã món: ").strip()
    name = input("Nhập tên món: ").strip()
    
    try:
        price = int(input("Nhập giá bán: ").strip())
    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    if not is_valid_price(price):
        print("Giá bán không hợp lệ!")
        return

    if find_drink(menu, code):
        print("Mã món đã tồn tại trong hệ thống!")
        return

    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f"\nThành công: Đã thêm món {new_drink.name} vào thực đơn!")