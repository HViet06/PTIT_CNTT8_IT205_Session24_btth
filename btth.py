class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def get_price(self):
        return self.__price

    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Gia khong hop le")

    def toggle_available(self):
        self.is_available = not self.is_available

def them_do_uong():
    code = input("Nhập mã món: ")
    name = input("Nhập tên món: ")
    try:
        price = int(input("Nhập giá bán: "))
    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return
    if price <= 0:
        print("Giá bán không hợp lệ!")
        return
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")

def cap_nhat_trang_thai():
    code = input("Nhập mã món cần cập nhật: ")
    found = False
    for drink in menu:
        if drink.code == code:
            drink.toggle_available()
            found = True
            print(f"Đã cập nhật trạng thái món {code}.")
            print("Trạng thái hiện tại:", "Đang bán" if drink.is_available else "Ngừng bán")
            break
    if not found:
        print("Không tìm thấy món có mã này!")


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

menubar = """
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4):
"""

while True:
    print(menubar)
    choice = int(input("Moi nhap lua chon: "))
    if choice == 1:
        for drink in menu:
            print(f"{drink.code} {drink.name} {drink.get_price}")
    elif choice == 2:
        them_do_uong()

    elif choice ==3:
        
        pass
    elif choice ==4:
        print("Thoat chuong trinh")
        break
    else:
        print("Khong hop le")