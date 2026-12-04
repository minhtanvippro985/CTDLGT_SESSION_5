"""Nghiệp vụ lịch sử giao dịch ví ZaloPay của một người dùng.

Mỗi giao dịch là một list: [mã giao dịch, loại "NAP" hoặc "CHI", số tiền (đồng)]. Lịch sử xếp theo thời gian.
Số dư = tổng NAP - tổng CHI. Có hai cách cài: ĐỆ QUY (theo chỉ số, không cắt list) và VÒNG LẶP.
"""
import timeit

RECURSION_SAFE = 500           # lịch sử dài hơn mức này thì không dùng bản đệ quy
SAMPLE_TXS = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    """Tính số dư đệ quy theo chỉ số, không cắt list."""
    if i >= len(txs):
        return 0

    tx = txs[i]
    amount = tx[2] if tx[1] == "NAP" else -tx[2]
    return amount + net_rec(txs, i + 1)


def net_loop(txs):
    """Tính số dư bằng vòng lặp."""
    total = 0

    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]

    return total


def balance(txs):
    """Chọn đệ quy hoặc vòng lặp tùy độ dài lịch sử."""
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"

    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    """Tìm giao dịch CHI lớn nhất bằng đệ quy theo chỉ số."""
    if i >= len(txs):
        return None

    current = txs[i]
    best_rest = largest_spend(txs, i + 1)

    if current[1] != "CHI":
        return best_rest

    if best_rest is None or current[2] >= best_rest[2]:
        return current

    return best_rest


def add_tx(txs, kind_text, amount_text):
    """Kiểm tra rồi thêm giao dịch mới vào lịch sử."""
    kind = kind_text.strip().upper()

    if kind not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    if kind == "CHI":
        current_balance = net_loop(txs)
        if amount > current_balance:
            raise ValueError(
                f"Số dư không đủ: còn {money(current_balance)}"
            )

    code = f"ZP{len(txs) + 1:03d}"
    tx = [code, kind, amount]
    txs.append(tx)
    return tx


def benchmark(sizes, number=20):
    """Đo thời gian trung bình của hai cách tính, đơn vị mili giây."""
    results = []

    for n in sizes:
        txs = make_big_txs(n)

        rec_seconds = timeit.timeit(
            lambda: net_rec(txs),
            number=number,
        )
        loop_seconds = timeit.timeit(
            lambda: net_loop(txs),
            number=number,
        )

        rec_ms = rec_seconds * 1000 / number
        loop_ms = loop_seconds * 1000 / number
        results.append((n, rec_ms, loop_ms))

    return results


def recursion_fails(n):
    """Kiểm tra net_rec có vượt giới hạn đệ quy với n giao dịch không."""
    txs = make_big_txs(n)

    try:
        net_rec(txs)
    except RecursionError:
        return True

    return False