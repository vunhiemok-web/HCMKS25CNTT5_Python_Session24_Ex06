from .utils import find_drink

def update_status(menu):
    print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
    code = input("Nhập mã món cần cập nhật: ").strip()
    
    drink = find_drink(menu, code)
    if not drink:
        print("Không tìm thấy món có mã này!")
        return
    
    drink.toggle_available()