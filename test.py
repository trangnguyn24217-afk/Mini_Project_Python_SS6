price = int(input("Nhập đơn giá của sản phẩm đã mua: "))
quantity = int(input("Nhập số lượng sản phẩm mua: "))
total = price * quantity

if total >= 1000000:
    total *= 0.1
else:
    total *= 1
print("Tổng số tiền mà khách hàng thanh toán là: ", total, "VNĐ")

