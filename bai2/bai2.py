total_defective = 0
while True:
    defective = 0
    defective = int(input("nhập số lượng hàng lỗi của từng quầy: "))
    if defective == -1:
        break
    total_defective += defective
    

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective}")