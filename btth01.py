# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# INPUT
# Chọn chức năng từ menu
# Nhập thông tin sản phẩm khi thêm/sửa/xóa
# OUTPUT
# Danh sách sản phẩm trong giỏ hàng
# Tổng số lượng, tổng tiền
# Thông báo kết quả thao tác
# GIẢI PHÁP
# Dùng list chứa các dictionary để lưu sản phẩm
# Duyệt danh sách để tìm, thêm, sửa, xóa
# Kiểm tra dữ liệu hợp lệ trước khi xử lý
# THUẬT TOÁN
# 1. Hiển thị menu
# 2. Nhận lựa chọn từ người dùng
# 3. Thực hiện chức năng tương ứng
# 4. Kiểm tra các trường hợp lỗi
# 5. Lặp lại đến khi chọn thoát

# TRIỂN KHAI CODE
cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("""
    SHOPEE CART MANAGEMENT SYSTEM
    1. Xem chi tiết giỏ hàng & Tính tổng tiền
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật số lượng của một sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    """)

    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            if len(cart_items) == 0:
                print("Giỏ hàng đang trống.")
            else:
                print("--- CHI TIẾT GIỎ HÀNG ---")
                print(
                    f"{'STT':<5}{'Mã SP':<10}{'Tên sản phẩm':<25}"
                    f"{'SL':<5}{'Đơn giá':<15}{'Thành tiền'}"
                )

                total_quantity = 0
                total_price = 0

                for index, item in enumerate(cart_items, start=1):
                    amount = item["number"] * item["price"]

                    total_quantity += item["number"]
                    total_price += amount

                    print(
                        f"{index:<5}"
                        f"{item['id']:<10}"
                        f"{item['name']:<25}"
                        f"{item['number']:<5}"
                        f"{item['price']:,}đ".ljust(15)
                        + f"{amount:,}đ"
                    )

                print("-" * 70)
                print(f"Tổng số lượng sản phẩm: {total_quantity}")
                print(f"TỔNG TIỀN THANH TOÁN: {total_price:,}đ")

        case "2":
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")

            quantity = input("Nhập số lượng: ")
            price = input("Nhập đơn giá: ")

            if not quantity.isdigit() or not price.isdigit():
                print("Vui lòng nhập số.")
                continue

            quantity = int(quantity)
            price = int(price)

            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ.")
                continue

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] += quantity
                    found = True
                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if not found:
                cart_items.append(
                    {
                        "id": product_id,
                        "name": product_name,
                        "number": quantity,
                        "price": price
                    }
                )
                print("Thêm sản phẩm thành công.")

        case "3":
            product_id = input("Nhập mã sản phẩm cần cập nhật: ")

            new_quantity = input("Nhập số lượng mới: ")

            if not new_quantity.isdigit():
                print("Vui lòng nhập số.")
                continue

            new_quantity = int(new_quantity)

            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] = new_quantity
                    found = True
                    print("Cập nhật thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ")

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")