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

    print("\n" + "=" * 60)
    print(f"{"===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG AMAZON ===== ":>10}")
    print("=" * 60)
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm hoặc tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Thoát")
    print("=" * 60)

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ.")
        continue

    choice = int(choice)

    match choice:
        case 1:
            print("\n" + "-" * 80)
            print(f"{'Mã SP':<10} | {'Tên sản phẩm':<30} | {'SL':<10} | {'Đơn giá':<15}")
            print("-" * 80)

            total_number = 0
            total_money = 0

            for product in cart_items:
                print(
                    f"{product['id']:<10}"
                    f"{product['name']:<30}"
                    f"{product['number']:<10}"
                    f"{product['price']:<15}"
                )

                total_number += product["number"]
                total_money += product["number"] * product["price"]

            print("-" * 80)
            print(f"Tổng số lượng sản phẩm: {total_number}")
            print(f"Tổng tiền: {total_money:,} VNĐ")
            print("-" * 80)

        case 2:
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            number = input("Nhập số lượng: ")
            price = input("Nhập đơn giá: ")

            if not number.isdigit() or not price.isdigit():
                print("Số lượng hoặc đơn giá không hợp lệ.")
                continue

            number = int(number)
            price = int(price)

            if number <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ.")
                continue

            is_found = False

            for product in cart_items:
                if product["id"] == product_id:
                    product["number"] += number
                    is_found = True
                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if not is_found:
                cart_items.append(
                    {
                        "id": product_id,
                        "name": product_name,
                        "number": number,
                        "price": price
                    }
                )
                print("Thêm sản phẩm thành công.")

        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ")
            new_number = input("Nhập số lượng mới: ")
            if not new_number.isdigit():
                print("Số lượng không hợp lệ.")
                continue

            new_number = int(new_number)

            if new_number <= 0:
                print("Số lượng không hợp lệ.")
                continue

            is_found = False
            for product in cart_items:
                if product["id"] == product_id:
                    product["number"] = new_number
                    is_found = True
                    print("Cập nhật thành công.")
                    break

            if not is_found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 4:
            product_id = input("Nhập mã sản phẩm cần xóa: ")
            is_found = False

            for product in cart_items:
                if product["id"] == product_id:
                    cart_items.remove(product)
                    is_found = True
                    print("Xóa sản phẩm thành công.")
                    break

            if not is_found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case 5:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ.")