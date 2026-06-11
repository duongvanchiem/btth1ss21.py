import logging
import os
import re


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when amount is less than or equal to 0."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Wallet management class."""

    def __init__(self):
        """Initialize wallet balance."""
        self.balance = 0

    def deposit(self, amount):
        """Deposit money into wallet."""
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """Transfer money to another account."""
        if amount <= 0:
            raise InvalidAmountError

        if self.balance < amount:
            raise InsufficientBalanceError

        if amount >= 10_000_000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone}. Current Balance: {self.balance}"
        )

    def check_balance(self):
        """Return current balance."""
        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )
        return self.balance


def display_menu():
    """Display main menu."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def input_amount():
    """Input amount safely."""
    while True:
        try:
            amount = int(input("Nhập số tiền: "))
            return amount

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error(
                "ValueError: Invalid numeric input."
            )


def deposit_money(wallet):
    """Handle deposit feature."""
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    try:
        amount = input_amount()

        wallet.deposit(amount)

        print(
            f"\nNạp tiền thành công: "
            f"+{amount:,} VND"
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )


def valid_phone(phone):
    """Validate phone number."""
    return bool(re.fullmatch(r"\d{10}", phone))


def transfer_money(wallet):
    """Handle transfer feature."""
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not valid_phone(phone):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = input_amount()

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công "
            f"tới số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )


def read_logs():
    """Read last 5 logs."""
    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT "
        "TRONG HỆ THỐNG ---"
    )

    if not os.path.exists(
        "momo_transactions.log"
    ):
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if not logs:
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )
        return

    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")


def show_balance(wallet):
    """Display current balance."""
    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.check_balance()

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )


def main():
    """Program entry point."""
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            read_logs()

        elif choice == "4":
            show_balance(wallet)

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )

            logging.info("System shutdown")

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()