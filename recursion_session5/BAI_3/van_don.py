"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách và gạch ngang, đổi chữ thường thành chữ hoa bằng đệ quy."""
    if text == "":
        return ""

    first = text[0]
    rest = text[1:]

    if first == " " or first == "-":
        return clean(rest)

    return first.upper() + clean(rest)


def luhn_sum(digits, double):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double:
        digit *= 2
        if digit > 9:
            digit -= 9

    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tìm chữ số cần thêm vào cuối 9 chữ số để mã đúng Luhn."""
    total = luhn_sum(body, True)
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch và kiểm tra mã có đúng dạng JT + 10 chữ số không."""
    code = clean(text)

    if (
        len(code) != 12
        or not code.startswith("JT")
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    """Kiểm tra chữ số cuối của mã có đúng theo Luhn không."""
    digits = code[2:]
    return luhn_sum(digits, False) % 10 == 0


def invalid_codes(codes):
    """Trả về các mã sai, giữ nguyên thứ tự và bỏ khoảng trắng hai đầu."""
    if codes == []:
        return []

    original = codes[0].strip()
    rest = codes[1:]

    try:
        normalized = normalize(original)
        valid = is_valid(normalized)
    except ValueError:
        valid = False

    if valid:
        return invalid_codes(rest)

    return [original] + invalid_codes(rest)


def receive(parcels, code_text, name):
    """Kiểm tra và thêm đơn mới; chỉ cập nhật danh sách khi đơn hợp lệ."""
    code = normalize(code_text)

    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    recipient = name.strip()
    if recipient == "":
        raise ValueError("Người nhận không được để trống")

    parcel = [code, recipient]
    parcels.append(parcel)
    return parcel