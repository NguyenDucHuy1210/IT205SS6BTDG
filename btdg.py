quantity = int(input("nhập vào Số lượng tồn kho của mặt hàng: "))
if quantity >= 50: 
    print('Tình trạng: Hàng đầy kho')
elif 10 <= quantity and quantity < 50:
    print('Tình trạng: Mức an toàn')
else:
    print('Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm')

total_defective = 0
while True:
    defective = 0
    defective = int(input("nhập số lượng hàng lỗi của từng quầy: "))
    if defective == -1:
        break
    total_defective += defective
    

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective}")
ton_kho = 100
while True:
    quantity_exported = int(input('Số lượng muốn xuất: '))
    if quantity_exported < 0 :
        print('Không được nhập số âm, vui lòng nhập lại!')
        continue
    elif quantity_exported > ton_kho:
        print('Kho không đủ hàng, vui lòng nhập lại!')
        continue
    ton_kho = ton_kho - quantity_exported
    print(f"Tồn kho còn lại: {ton_kho}")
    break
