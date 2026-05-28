# 1. Phân tích Input / Output
# Input
# Danh sách cart_items khởi tạo mặc định chứa danh sách các sản phẩm (mỗi sản phẩm là một list gồm ID kiểu chuỗi, Tên kiểu chuỗi,                                                                    Số lượng kiểu số nguyên, 
# Đơn giá kiểu số nguyên).
# Lựa chọn từ menu của người dùng (số nguyên từ 1 đến 5).
# Dữ liệu nhập vào khi thêm/sửa/xóa: Mã sản phẩm (chuỗi), Tên sản phẩm (chuỗi), Số lượng (số nguyên), Đơn giá (số nguyên).
# Output:
# Giao diện menu điều khiển dạng văn bản.
# Bảng thống kê chi tiết giỏ hàng kèm theo tính toán tổng số lượng và tổng tiền.
# Các thông báo thao tác thành công hoặc thông báo lỗi (bẫy dữ liệu) tương ứng.
# 2. Đề xuất giải pháp
# Sử dụng vòng lặp while True để duy trì menu chương trình cho đến khi người dùng chọn thoát.
# Sử dụng khối lệnh try...except ValueError để bắt lỗi nhập liệu (ví dụ: người dùng nhập chữ thay vì số cho Số lượng, Đơn giá hoặc Lựa chọn menu).
# Sử dụng vòng lặp for để duyệt qua danh sách cart_items nhằm tìm kiếm, cập nhật hoặc xóa sản phẩm.
# Kiểm tra điều kiện rẽ nhánh if...elif...else để xử lý các chức năng tương ứng và kiểm tra các Edge Cases (số lượng <= 0, đơn giá < 0).
# 3. Thiết kế thuật toán (Pseudocode)
# Khởi tạo danh sách cart_items.
# Bắt đầu vòng lặp vô hạn:
# Hiển thị menu 5 chức năng.
# Yêu cầu người dùng nhập choice.
# Nếu choice không phải số nguyên -> Báo lỗi, quay lại đầu vòng lặp.
# Nếu choice == 1: Duyệt cart_items, in định dạng bảng, cộng dồn tổng số lượng và tổng tiền -> Hiển thị kết quả.
# Nếu choice == 2: Nhập mã, tên, số lượng, đơn giá. Nếu số lượng <= 0 hoặc đơn giá < 0 -> Báo lỗi. Nếu mã đã tồn tại -> Cộng dồn số lượng. Nếu chưa 
# -> Thêm list mới vào cart_items.
# Nếu choice == 3: Nhập mã, số lượng mới. Nếu số lượng mới <= 0 -> Báo lỗi. Nếu tìm thấy mã -> Cập nhật số lượng. Nếu không -> In lỗi không tồn tại.
# Nếu choice == 4: Nhập mã cần xóa. Nếu tìm thấy -> Xóa khỏi danh sách. Nếu không -> In lỗi không tồn tại.
# Nếu choice == 5: Kết thúc vòng lặp (thoát chương trình).
# Khác: Cảnh báo nhập sai lựa chọn.

cart = [
    ["P001", "Điện thoại iPhone 15", 1, 25000000],
    ["P002", "Ốp lưng Silicon", 2, 150000]
]

while True:
    print("\n--- MENU SHOPEE CART ---")
    print("1. Xem giỏ hàng")
    print("2. Thêm / Cộng dồn")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            total_qty = 0
            total_price = 0
            print(f"{'Mã SP':<6} | {'Tên':<22} | {'SL':<4} | {'Đơn giá':<10} | {'Thành tiền'}")
            print("-" * 65)
            
            for item in cart:
                subtotal = item[2] * item[3]
                total_qty += item[2]
                total_price += subtotal
                print(f"{item[0]:<6} | {item[1]:<22} | {item[2]:<4} | {item[3]:<10} | {subtotal}")
            
            print("-" * 65)
            print(f"Tổng số lượng: {total_qty}")
            print(f"Tổng tiền: {total_price}")

        case "2":
            id = input("Nhập mã SP: ")
            name = input("Nhập tên: ")
            qty = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if qty <= 0 or price < 0:
                print("Lỗi: Số lượng > 0 và đơn giá >= 0")
                continue

            found = False
            for item in cart:
                if item[0] == id:
                    item[2] += qty
                    found = True
                    print("Đã cộng dồn số lượng.")
                    break
            
            if not found:
                cart.append([id, name, qty, price])
                print("Đã thêm sản phẩm mới.")

        case "3":
            id = input("Nhập mã SP cần sửa: ")
            qty = int(input("Nhập số lượng mới: "))
            
            if qty <= 0:
                print("Lỗi: Số lượng phải > 0")
                continue

            found = False
            for item in cart:
                if item[0] == id:
                    item[2] = qty
                    found = True
                    print("Đã cập nhật.")
                    break
            
            if not found:
                print("Mã SP không tồn tại.")

        case "4":
            id = input("Nhập mã SP cần xóa: ")
            found = False
            
            for item in cart:
                if item[0] == id:
                    cart.remove(item)
                    found = True
                    print("Đã xóa sản phẩm.")
                    break
            
            if not found:
                print("Mã SP không tồn tại.")

        case "5":
            print("Chương trình kết thúc.")
            break

        case _:
            print("Lỗi: Nhập sai chức năng. Vui lòng chọn 1-5.")