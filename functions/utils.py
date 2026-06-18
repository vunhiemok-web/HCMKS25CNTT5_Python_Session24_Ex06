def find_drink(menu, code: str):
    """Tìm món theo mã"""
    for drink in menu:
        if drink.code == code.upper():
            return drink
    return None