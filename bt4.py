print('============Hệ thống khai báo nhân sự mới==============');

while True :
    quantity = int(input('Vui lòng nhập số lượng nhân sự mới trong tháng này:'));
    if(quantity <= 0):
        print('[Lỗi] Số lượng không hợp lệ!Vui lòng nhập 1 con số lớn hơn 0.');
    else:
        print('[Thành công] Đã ghi nhận yêu cầu cấp phát tài sản cho',quantity,'nhân sự mới');
        print('------Chương trình kết thúc----------');
        break;
