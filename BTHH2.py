class NetflixAccount: 
    platform_name = "Netflix"
    max_profiles = 5
    
    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []
        
    @property
    def password(self):
        return "********"
        
    @property 
    def plan(self):
        return self.__plan
        
    @password.setter
    def password(self, new_password: str):
        # Bẫy 2: Lỗi bảo mật mật khẩu
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        else:
            self.__password = new_password

    @staticmethod
    def validate_email(email: str):
        return "@" in email and "." in email
        
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        # Bẫy 3: Vượt quá giới hạn Profile
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print(f"Thêm thành công Profile: {profile_name}")
    
    def upgrade_plan(self, new_plan): 
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công lên: {self.__plan}")
        else: 
            print("Gói cước không hợp lệ. Vui lòng chọn Basic, Standard, hoặc Premium.")
            
    def display_info(self):
        print(f"Tên Nền tảng: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"Danh sách người xem ({len(self.profiles)}/{self.max_profiles}): {self.profiles}")

    # ================= CÁC HÀM XỬ LÝ (ACTION) ĐỂ MAIN CHỈ CÒN 1 DÒNG =================
    
    @staticmethod
    def action_register_account():
        while True: 
            email = input("Nhập Email: ")
            # Bẫy 1: Email sai định dạng
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
                
            password = input("Nhập Mật khẩu: ")
            account = NetflixAccount(email)
            try:
                # Gọi setter để kiểm tra Bẫy 2
                account.password = password
                print("Đăng ký tài khoản thành công!")
                return account
            except ValueError as e:
                print(f"Lỗi: {e}")
                # Vòng lặp sẽ quay lại cho người dùng nhập lại từ đầu

    @staticmethod
    def action_view_info(account):
        # Bẫy 4: Thao tác khi chưa đăng nhập
        if account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        else:
            account.display_info()

    @staticmethod
    def action_add_profile(account):
        # Bẫy 4
        if account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            return
            
        profile_name = input("Nhập tên Profile mới: ")
        account.add_profile(profile_name)

    @staticmethod
    def action_upgrade_plan(account):
        # Bẫy 4
        if account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            return
            
        print("Các gói cước: Basic, Standard, Premium")
        new_plan = input("Nhập tên gói cước muốn nâng cấp: ")
        account.upgrade_plan(new_plan)

    @classmethod
    def action_update_policy(cls):
        try:
            limit = int(input("Nhập số lượng Profile tối đa mới: "))
            if limit <= 0:
                print("Số lượng phải lớn hơn 0")
            else:
                cls.update_max_profiles(limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành [{cls.max_profiles}]")
        except ValueError:
            print("Vui lòng nhập số nguyên")


def main(): 
    current_account = None
    while True :
        print("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
        """)
        choice = input("Chọn chức năng (1-6): ").strip()
        
        # CÁC CASE BÂY GIỜ CHỈ CÒN 1 DÒNG VÀ GỌI THẲNG TỪ CLASS (Giống hệt cách bạn thiết kế)
        match choice:
            case "1": current_account = NetflixAccount.action_register_account()
            case "2": NetflixAccount.action_view_info(current_account)
            case "3": NetflixAccount.action_add_profile(current_account)
            case "4": NetflixAccount.action_upgrade_plan(current_account)
            case "5": NetflixAccount.action_update_policy()
            case "6": break
            case _: print("Lựa chọn không phù hợp")

if __name__ == "__main__":
    main()