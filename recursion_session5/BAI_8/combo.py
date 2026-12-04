"""Nghiệp vụ gợi ý combo trong ngân sách cho quán Cơm Tấm Phúc Lộc Thọ trên GrabFood.

Thực đơn là list các món [mã món, tên món, giá (đồng)]. Một combo là một tập các món khác nhau (mỗi món nhiều nhất một phần),
không rỗng, tổng giá không vượt ngân sách. Các hàm liệt kê, đếm combo viết bằng ĐỆ QUY.
"""
import timeit
from functools import lru_cache

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> "99.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 10.000 đến 2.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Giải pháp 1. Số combo (tập món không rỗng) có tổng giá <= budget; prices là list giá. Không làm đổi prices."""
    def count_from(index, total, has_item):
        if index == len(prices):
            return int(has_item and total <= budget)

        # Mỗi món có hai khả năng: bỏ qua hoặc lấy món đó.
        without_current = count_from(index + 1, total, has_item)
        with_current = count_from(index + 1, total + prices[index], True)
        return without_current + with_current

    return count_from(0, 0, False)


def count_combos_v2(prices, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt khi ngân sách nhỏ so với thực đơn;
    40 món, ngân sách 200.000đ trong 1 giây. Không làm đổi prices."""
    @lru_cache(maxsize=None)
    def count_from(index, remaining):
        if index == len(prices):
            return 0

        # Mọi combo có món đầu tiên là món hiện tại được đếm ở nhánh này.
        without_current = count_from(index + 1, remaining)
        with_current = 0
        if prices[index] <= remaining:
            with_current = 1 + count_from(index + 1, remaining - prices[index])
        return without_current + with_current

    return count_from(0, budget)


def best_combo(menu, budget):
    """Combo có tổng giá lớn nhất không vượt budget; nhiều combo cùng tổng thì chọn combo ít món hơn,
    vẫn bằng thì chọn combo có món đứng trước trong thực đơn (so lần lượt chỉ số món). Trả về list món theo thứ tự thực đơn,
    hoặc [] nếu không món nào vừa ngân sách. Đệ quy."""
    best_indices = None
    best_total = None
    selected_indices = []

    def search(index, total):
        nonlocal best_indices, best_total

        if index == len(menu):
            if not selected_indices or total > budget:
                return

            current_indices = tuple(selected_indices)
            if (
                best_total is None
                or total > best_total
                or (
                    total == best_total
                    and (
                        len(current_indices) < len(best_indices)
                        or (
                            len(current_indices) == len(best_indices)
                            and current_indices < best_indices
                        )
                    )
                )
            ):
                best_total = total
                best_indices = current_indices
            return

        # Bỏ món hiện tại.
        search(index + 1, total)

        # Chọn món hiện tại; danh sách chỉ số giữ nguyên thứ tự thực đơn.
        selected_indices.append(index)
        search(index + 1, total + menu[index][2])
        selected_indices.pop()

    search(0, 0)
    if best_indices is None:
        return []
    return [menu[index] for index in best_indices]


def benchmark(sizes, budget=150000, number=1):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for size in sizes:
        prices = make_big_prices(size)
        v1_seconds = timeit.timeit(
            lambda: count_combos_v1(prices, budget), number=number
        )
        v2_seconds = timeit.timeit(
            lambda: count_combos_v2(prices, budget), number=number
        )
        results.append(
            (size, v1_seconds * 1000 / number, v2_seconds * 1000 / number)
        )
    return results