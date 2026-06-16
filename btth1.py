class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = None  
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        if not value or value.strip() == "":
            print("Tên tài khoản không được để trống!")
            return
        self._account_name = " ".join(value.strip().split()).upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm!")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return False
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
        return True

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0.")
            return False
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0.")
            return False
        
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
            
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        return True

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

def handle_create_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
        if BankAccount.validate_account_number(acc_num):
            break
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")
    
    while True:
        acc_name = input("Nhập tên chủ tài khoản: ")
        if not acc_name or acc_name.strip() == "":
            print("Tên tài khoản không được để trống!")
        else:
            break
            
    account = BankAccount(acc_num, acc_name)
    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Tên chủ tài khoản: {account.account_name}")
    return account


def handle_view_info(account):
    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    account.display_info()


def handle_transaction(account):
    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    sub_choice = input("Chọn loại giao dịch (1-2): ").strip()
    
    if sub_choice not in ["1", "2"]:
        print("Lựa chọn loại giao dịch không hợp lệ.")
        return

    try:
        amount = int(input("Nhập số tiền giao dịch: ").strip())
        if sub_choice == "1":
            account.deposit(amount)
        elif sub_choice == "2":
            account.withdraw(amount)
        
        print(f"Số dư mới: {account.balance:,} VND")
    except ValueError:
        print("Vui lòng nhập số tiền là một số nguyên hợp lệ!")


def handle_update_name(account):
    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    
    if not new_name or new_name.strip() == "":
        print("Tên tài khoản không được để trống")
        return

    account.account_name = new_name  # Gán qua setter
    print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def handle_change_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: ").strip())
        BankAccount.update_transaction_fee(new_fee)
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")

current_account = None

while True:
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")
    
    choice = input("Chọn chức năng (1-6): ").strip()
    if choice == "6":
        print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
        break
    elif choice == "1":
        current_account = handle_create_account()
        
    elif choice == "5":
        handle_change_fee()

    elif choice in ["2", "3", "4"]:
        if current_account is None:
            print("\nHệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        else:
            if choice == "2":
                handle_view_info(current_account)
            elif choice == "3":
                handle_transaction(current_account)
            elif choice == "4":
                handle_update_name(current_account)
                    
    else:
        print("\nChức năng không hợp lệ. Vui lòng chọn từ 1 đến 6.")