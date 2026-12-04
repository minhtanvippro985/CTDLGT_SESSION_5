"""Menu dòng lệnh cho lịch sử giao dịch ví ZaloPay."""
from vi_dien_tu import (
    RECURSION_SAFE,
    add_tx,
    balance,
    benchmark,
    largest_spend,
    make_big_txs,
    make_txs,
    money,
    recursion_fails,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def main():
    """Chạy vòng lặp menu và điều phối các chức năng."""
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                total, method = balance(txs)
                print(
                    f"Số dư: {money(total)} "
                    f"(tính bằng {method}, {len(txs)} giao dịch)"
                )

                if len(txs) <= RECURSION_SAFE:
                    spend = largest_spend(txs)
                    if spend is None:
                        print("Không có khoản chi.")
                    else:
                        print(
                            f"Khoản chi lớn nhất: {spend[0]} "
                            f"{money(spend[2])}"
                        )

            case "2":
                kind = input("Loại (NAP/CHI): ")
                amount = input("Số tiền (đồng): ")

                try:
                    tx = add_tx(txs, kind, amount)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    total, _ = balance(txs)
                    print(f"Đã ghi {tx[0]}. Số dư: {money(total)}")

            case "3":
                txs[:] = make_txs() + make_big_txs(20000)
                print(f"Đã nạp lịch sử {len(txs)} giao dịch.")

            case "4":
                print("n | đệ quy (ms) | vòng lặp (ms)")
                for n, rec_ms, loop_ms in benchmark((200, 400, 800)):
                    print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")

                if recursion_fails(5000):
                    result = "gặp RecursionError"
                else:
                    result = "không gặp RecursionError"
                print(f"Đệ quy với 5000 giao dịch: {result}")

            case "5":
                print("Đã đăng xuất ví. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
