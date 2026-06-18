class Drink:
    """Class đại diện cho một món đồ uống - OOP Encapsulation"""

    def __init__(self, code: str, name: str, price: int):
        self.code = code.upper()
        self.name = name.title()
        self.__price = price
        self.is_available = True

    @property
    def price(self) -> int:
        return self.__price

    def toggle_available(self):
        """Đảo trạng thái kinh doanh"""
        self.is_available = not self.is_available
        status = "Đang bán" if self.is_available else "Ngừng bán"
        print(f"Đã cập nhật trạng thái món {self.code}.")
        print(f"Trạng thái hiện tại: {status}")


def is_valid_price(price: int) -> bool:
    """Kiểm tra giá hợp lệ"""
    return price > 0