# Phân tích: lịch sử ví ZaloPay

## Input / Output

| Chức năng | Input | Kết quả / lỗi |
|----|----|----|
| Xem số dư | Không | Số dư, phương pháp tính; khoản CHI lớn nhất nếu lịch sử <= 500 |
| Nạp hoặc chi | Loại, số tiền | Mã giao dịch và số dư; báo lỗi nếu loại/số tiền sai hoặc chi quá số dư |
| Nạp lịch sử dài | Không | 6 giao dịch mẫu + 20.000 giao dịch giả lập |
| Đo hiệu năng | Không | Thời gian đệ quy/vòng lặp với n=200, 400, 800; kết quả thử 5.000 tầng |
| Thoát | Không | Thông báo đăng xuất |

## Luồng chương trình

Khởi tạo lịch sử mẫu, lặp menu đến khi chọn thoát. balance() chọn đệ quy khi có tối đa 500 giao dịch, nếu dài hơn thì dùng vòng lặp. Lỗi nghiệp vụ được in ra và menu tiếp tục.

## Call stack của net_rec

Với 3 giao dịch: net_rec(0) -> net_rec(1) -> net_rec(2) -> net_rec(3) (điều kiện dừng), sau đó trả kết quả ngược lên.

Với n giao dịch: tối đa n+1 khung bộ nhớ phụ **O(n)**.

 Giới hạn đệ quy máy đo: **1000** : 5000 giao dịch gây recursionerror

## Đo đệ quy và vòng lặp

Python 3.15.2; thời gian trung bình (ms, một lần chạy):

| n | Đệ quy | Vòng lặp |
|---:|---:|---:|
| 200 | 0.018 | 0.005 |
| 400 | 0.041 | 0.010 |
| 800 | 0.106 | 0.020 |

đệ quy dùng **O(n)** bộ nhớ ngăn xếp, vòng lặp dùng **O(1)** không tăng giới hạn đệ quy vì tốn stack,  gây lỗi sâu hơn và không xử lý gốc vấn đề,  lịch sử dài nên dùng vòng lặp