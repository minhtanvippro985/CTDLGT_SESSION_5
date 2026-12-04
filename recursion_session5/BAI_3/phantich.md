# Phân tích ngắn: mã vận đơn J&T

## Hàm trong van_don.py

| Hàm | Cách hoạt động |
|----|----|
| make_parcels() | Trả về bản sao danh sách đơn mẫu. |
| clean(text) | Đệ quy bỏ dấu cách, dấu -, đổi chữ hoa; dừng khi chuỗi rỗng. |
| luhn_sum(digits, double) | Tính tổng Luhn từ phải sang trái; mỗi bước đảo trạng thái nhân đôi; dừng khi hết chữ số. |
| check_digit(body) | Tính chữ số cần thêm để tổng Luhn chia hết cho 10. |
| normalize(text) | Làm sạch, kiểm tra dạng JT + 10 chữ số; sai dạng thì báo ValueError. |
| is_valid(code) | Kiểm tra tổng Luhn của 10 chữ số có chia hết cho 10 không. |
| invalid_codes(codes) | Đệ quy lọc mã sai dạng hoặc sai Luhn, giữ thứ tự; dừng khi danh sách rỗng. |
| receive(parcels, code_text, name) | Kiểm tra mã, mã trùng và tên; chỉ thêm đơn khi mọi dữ liệu hợp lệ. |

## Luồng chương trình

main() tạo danh sách mẫu, hiện menu và gọi chức năng tương ứng: kiểm tra mã, nhận đơn, lọc lô mã, xem đơn hoặc thoát. check_menu() xử lý kiểm tra một mã hoặc tính chữ số kiểm tra.

## Tính Luhn

Với luhn_sum("8402193752", False), xử lý từ phải sang trái:

| Chữ số | Gấp đôi? | Giá trị cộng |
|---:|:---:|---:|
| 2 | Không | 2 |
| 5 | Có | 1 |
| 7 | Không | 7 |
| 3 | Có | 6 |
| 9 | Không | 9 |
| 1 | Có | 2 |
| 2 | Không | 2 |
| 0 | Có | 0 |
| 4 | Không | 4 |
| 8 | Có | 7 |

tổng là 40

## Độ phức tạp

Trong clean, cắt text\[1:\] mỗi lần tạo chuỗi mới. Với chuỗi dài n, tổng ký tự bị chép là 1 + 2 + ... + (n-1), nên thời gian là O(n^2).