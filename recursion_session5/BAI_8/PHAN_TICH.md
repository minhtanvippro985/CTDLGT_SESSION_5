# Phân tích bài 8: gợi ý combo

## 1. Input / Output

| Chức năng | Input | Output / trường hợp lỗi |
|---|---|---|
| Xem thực đơn | Không có | In mã, tên và giá món |
| Gợi ý combo | Ngân sách 10.000–2.000.000đ | Combo gần ngân sách nhất; nếu không có món phù hợp thì báo không có combo |
| Đếm combo | Chọn cách đếm và nhập ngân sách | In số combo lựa chọn hoặc ngân sách sai thì báo lỗi |
| Đo tốc độ | Không có | Thời gian hai cách đếm với 16, 18, 20 món |
| Thoát | Chọn 5 | In lời chào và kết thúc |

Combo phải không rỗng, mỗi món lấy tối đa một lần và tổng giá không vượt ngân sách. Các hàm nghiệp vụ nhận dữ liệu qua tham số; main.py phụ trách nhập và in.

## 2. Luồng chương trình

Hiện menu lặp lại cho đến khi chọn thoát. Tùy lựa chọn, chương trình in thực đơn, kiểm tra ngân sách rồi gợi ý đếm combo, hoặc đo tốc độ dữ liệu nhập sai được báo lỗi và quay lại menu.

## 3. Hai cách đếm combo

### Cách 1: duyệt tập con

Với mỗi món, đệ quy chọn lấy hoặc bỏ  Với n món, có 2^n tập con. Ở lá, đếm tập con không rỗng nếu tổng giá vừa ngân sách.

Ví dụ cây gọi với ba món:

text
                    bắt đầu
                 /          \
              bỏ A          lấy A
             /    \         /    \
          bỏ B   lấy B   bỏ B   lấy B
          / \     / \     / \     / \
         0   1   0   1   0   1   0   1  (bỏ/lấy C)


Cây có 8 lá, tương ứng 8 tập con. Combo rỗng bị loại ở lá. Thời gian O(2^n), bộ nhớ đệ quy O(n).

### Cách 2: đệ quy có ghi nhớ

F(i, r) là số combo dùng các món từ vị trí i trở đi, khi còn r đồng:

text
F(i, r):
    nếu hết món: trả 0
    kết quả = F(i + 1, r)              # bỏ món i
    nếu giá[i] <= r:
        kết quả += 1 + F(i + 1, r - giá[i])  # lấy món i
    trả kết quả


1 tính combo chỉ có món i; phần đệ quy tính các combo ghép thêm món sau. Vì vậy không đếm combo rỗng. Cache lưu kết quả theo (i, r) để không tính lại. Nếu món hiện tại đắt hơn số tiền còn lại thì bỏ nhánh lấy món đó: giá món đều dương nên các món sau không thể làm tổng rẻ hơn.

### Các hàm còn lại

- best_combo: thử lấy bỏ từng món; ưu tiên tổng cao nhất, rồi ít món nhất, rồi món đứng trước trong thực đơn.
- benchmark: dùng timeit đo hai hàm và trả thời gian theo mili giây.
- main: chạy menu, kiểm tra dữ liệu nhập và hiển thị kết quả.

## 4. So sánh và kết quả đo

| Tiêu chí | Cách 1 | Cách 2 |
|---|---|---|
| Tốc độ | O(2^n), chậm khi nhiều món | Nhanh hơn nhờ cache và bỏ nhánh quá ngân sách |
| Bộ nhớ phụ | O(n) | Cache tối đa O(nB), với B là ngân sách |
| Độ sâu đệ quy | O(n) | O(n) |
| Dễ hiểu | Đơn giản, dễ theo dõi | Cần hiểu trạng thái và cache |
| 40 món | Không phù hợp (2^40 tập con) | Đạt yêu cầu dưới 1 giây với ngân sách 200.000đ |

Đo bằng timeit, một lần chạy, Python 3.14.5:

| Số món | Cách 1 (ms) | Cách 2 (ms) |
|---:|---:|---:|
| 16 | 32.81 | 0.27 |
| 18 | 139.96 | 0.30 |
| 20 | 677.12 | 0.34 |

Chọn cách 2 khi cần đếm thực đơn lớn vì nhanh hơn rõ rệt
 Cách 1 phù hợp để học đệ quy và đối chiếu kết quả trên dữ liệu nhỏ. Thời gian đo có thể thay đổi tùy máy.
