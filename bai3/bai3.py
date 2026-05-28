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