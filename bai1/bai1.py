quantity = int(input("nhập vào Số lượng tồn kho của mặt hàng: "))
if quantity >= 50: 
    print('Tình trạng: Hàng đầy kho')
elif 10 <= quantity and quantity < 50:
    print('Tình trạng: Mức an toàn')
else:
    print('Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm')



